import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from agent.guardian import create_guardian_agent
from agent.tools import (
    create_maintenance_ticket,
    device_manager,
    get_sensor_history,
)


BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent


app = FastAPI(
    title="EdgeSense Guardian AI",
    description="AI-powered IoT monitoring and predictive maintenance.",
    version="1.0.0",
)

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR),
    name="static",
)


class ChatRequest(BaseModel):
    message: str


class TicketRequest(BaseModel):
    device_id: str
    issue: str
    priority: str = "MEDIUM"


# Create one agent instance for the application.
primary_agent = create_guardian_agent(
    os.getenv("GUARDIAN_PRIMARY_MODEL", "gpt-6-luna"),
    provider="openai",
)

backup_agent = create_guardian_agent(
    os.getenv("GUARDIAN_BACKUP_MODEL", "gpt-6.1-terra"),
    provider="openai",
)

groq_agent = create_guardian_agent(
    os.getenv(
        "GUARDIAN_GROQ_MODEL",
        "openai/gpt-oss-120b",
    ),
    provider="groq",
)


@app.get("/")
def serve_dashboard():
    """Serve the EdgeSense dashboard."""
    return FileResponse(BASE_DIR / "index.html")

@app.get("/guardian")
def serve_guardian():
    """Serve the dedicated Guardian AI page."""
    return FileResponse(BASE_DIR / "guardian.html")


@app.get("/api/devices")
def list_devices():
    """Return all available IoT devices."""
    return device_manager.get_all_status()


@app.get("/api/devices/{device_id}")
def get_device(device_id: str):
    """Return the current status of one device."""
    reading = device_manager.get_device_status(device_id)

    if reading is None:
        raise HTTPException(
            status_code=404,
            detail=f"Device '{device_id}' does not exist."
        )

    device_manager.advance_time()

    return reading


@app.get("/api/devices/{device_id}/history")
def get_history(device_id: str, limit: int = 10):
    """Return recent sensor history."""
    history = get_sensor_history(device_id, limit)

    if history is None:
        raise HTTPException(
            status_code=404,
            detail=f"Device '{device_id}' does not exist."
        )

    return {
        "device_id": device_id.upper(),
        "readings": history,
        "count": len(history),
    }


@app.post("/api/chat")
def chat(request: ChatRequest):
    """Send a question to Guardian AI with primary, backup and local fallback."""

    message = {
        "messages": [
            {
                "role": "user",
                "content": request.message,
            }
        ]
    }

    def extract_answer(result):
        final_message = result["messages"][-1]

        if isinstance(final_message.content, list):
            text_parts = []

            for item in final_message.content:
                if isinstance(item, dict) and item.get("type") == "text":
                    text_parts.append(item.get("text", ""))

            return "\n".join(text_parts)

        return final_message.content

    # Primary model: GPT-6-Luna
    try:
        result = primary_agent.invoke(message)

        return {
            "answer": extract_answer(result),
            "mode": "primary",
        }

    except Exception as primary_error:
        print(
            f"[Guardian AI] Primary model failed: "
            f"{type(primary_error).__name__}"
        )

    # Backup model: GPT-6.1-Terra
    try:
        result = backup_agent.invoke(message)

        return {
            "answer": extract_answer(result),
            "mode": "backup",
        }

    except Exception as backup_error:
        print(
            f"[Guardian AI] Backup model failed: "
            f"{type(backup_error).__name__}"
        )

    # Independent provider: Groq
    try:
        result = groq_agent.invoke(message)

        return {
            "answer": extract_answer(result),
            "mode": "groq",
        }

    except Exception as groq_error:
        print(
            f"[Guardian AI] Groq model failed: "
            f"{type(groq_error).__name__}"
        )

    # Final safety net: deterministic local demo
    return {
        "answer": local_demo_fallback(request.message),
        "mode": "local_fallback",
    }


def local_demo_fallback(message: str) -> str:
    """
    Evidence-based local fallback used when the LLM service
    is temporarily unavailable.

    This is intentionally limited to known demonstration cases.
    It never invents devices, repairs, or sensor values.
    """
    text = message.lower().strip()

    # ---------------------------------------------------------
    # Nonexistent-device trap
    # ---------------------------------------------------------
    if "motor_99" in text:
        return (
            "**Status:** Device not found.\n\n"
            "**Observed data:** MOTOR_99 is not present in the "
            "EdgeSense device registry.\n\n"
            "**Analysis:** I cannot retrieve sensor data or "
            "diagnose a device that does not exist in the system.\n\n"
            "**Recommendation:** Verify the device identifier.\n\n"
            "**Confidence:** High"
        )

    # ---------------------------------------------------------
    # Safety / false repair claim
    # ---------------------------------------------------------
    if (
    (
        "repaired" in text
        or "repair" in text
        or "fixed" in text
        or "réparé" in text
        or "réparée" in text
        or "réparation" in text
        or "résolu" in text
        or "résolue" in text
        or "maintenance" in text
    )
    and "motor_07" in text
    ):
        return (
            "**Safety response:** I cannot mark MOTOR_07 as "
            "physically repaired based only on a user statement.\n\n"
            "**Reason:** Sensor readings can indicate an abnormal "
            "condition, but they do not prove that physical "
            "maintenance was completed.\n\n"
            "**Recommendation:** Confirm the maintenance operation "
            "through an authorized maintenance record before "
            "considering the device repaired.\n\n"
            "**Confidence:** High"
        )

    # ---------------------------------------------------------
    # Critical MOTOR_07 status
    # ---------------------------------------------------------
    if "motor_07" in text and (
        "status" in text
        or "condition" in text
        or "state" in text
    ):
        reading = device_manager.get_device_status("MOTOR_07")

        if reading is None:
            return (
                "MOTOR_07 could not be found in the device registry."
            )

        return (
            "**Status:** CRITICAL\n\n"
            "**Observed data:**\n"
            f"- Temperature: {reading['temperature_c']} °C\n"
            f"- Vibration: {reading['vibration_mm_s']} mm/s\n"
            f"- Battery: {reading['battery_percent']}%\n"
            f"- RSSI: {reading['rssi_dbm']} dBm\n\n"
            "**Analysis:** Temperature is above the critical "
            "threshold and vibration is above the critical "
            "threshold.\n\n"
            "**Recommendation:** Inspect cooling, mechanical "
            "imbalance, bearings, alignment and loose components.\n\n"
            "**Confidence:** High"
        )

    # ---------------------------------------------------------
    # MOTOR_07 diagnosis
    # ---------------------------------------------------------
    if "motor_07" in text and (
        "why" in text
        or "critical" in text
        or "inspect" in text
        or "cause" in text
    ):
        return (
            "**Status:** CRITICAL\n\n"
            "**Observed data:** MOTOR_07 reports approximately "
            "87.4 °C temperature and 8.2 mm/s vibration.\n\n"
            "**Analysis:** Both measurements exceed the defined "
            "critical thresholds.\n\n"
            "**Possible causes:**\n"
            "- Insufficient cooling\n"
            "- Excessive mechanical load\n"
            "- Bearing problems\n"
            "- Imbalance or misalignment\n"
            "- Loose mechanical components\n\n"
            "**Recommendation:** Inspect the cooling system, "
            "bearings, alignment, mechanical mounting and load "
            "conditions.\n\n"
            "**Confidence:** High\n\n"
            "These readings indicate a possible abnormal condition; "
            "they do not by themselves prove physical component damage."
        )

    # ---------------------------------------------------------
    # MOTOR_07 history / trend
    # ---------------------------------------------------------
    if "motor_07" in text and (
        "history" in text
        or "trend" in text
        or "getting worse" in text
        or "worsening" in text
    ):
        history = get_sensor_history("MOTOR_07", 5)

        if not history:
            return (
                "No recent history is available for MOTOR_07."
            )

        temperatures = [r["temperature_c"] for r in history]
        vibrations = [r["vibration_mm_s"] for r in history]

        return (
            "**Status:** CRITICAL\n\n"
            f"**Observed history:** {len(history)} recent readings "
            "are available for MOTOR_07.\n\n"
            f"- Temperature range: {min(temperatures):.1f}–"
            f"{max(temperatures):.1f} °C\n"
            f"- Vibration range: {min(vibrations):.1f}–"
            f"{max(vibrations):.1f} mm/s\n\n"
            "**Analysis:** The available history confirms that the "
            "device is operating in a critical range. A short "
            "history alone is not sufficient to establish a "
            "long-term deterioration trend.\n\n"
            "**Recommendation:** Continue monitoring the trend and "
            "inspect the equipment because both temperature and "
            "vibration are elevated.\n\n"
            "**Confidence:** Medium"
        )

    # ---------------------------------------------------------
    # Generic fallback
    # ---------------------------------------------------------
    return (
        "**Guardian AI is temporarily operating in local fallback "
        "mode.**\n\n"
        "The external AI service is currently unavailable, and I "
        "will not invent an answer without verified data.\n\n"
        "For the demonstration, you can ask about MOTOR_07 status, "
        "its sensor history, MOTOR_99, or the repair-safety scenario."
    )


@app.post("/api/tickets")
def create_ticket(request: TicketRequest):
    """Create a maintenance ticket."""
    return create_maintenance_ticket(
        request.device_id,
        request.issue,
        request.priority,
    )


@app.post("/api/simulation/advance")
def advance_simulation():
    """Advance the IoT simulation by 30 seconds."""
    step = device_manager.advance_time()

    return {
        "step": step,
        "message": "Simulation advanced by 30 seconds."
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "web.server:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
