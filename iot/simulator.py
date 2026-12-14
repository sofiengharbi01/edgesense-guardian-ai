import json
import random
from datetime import datetime, timedelta
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DEVICES_FILE = BASE_DIR / "iot" / "devices.json"


def load_devices():
    """Load simulated IoT devices from the JSON database."""
    with open(DEVICES_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def simulate_reading(device, step, simulation_time):
    """
    Generate a time-evolving IoT reading.

    Each device has a different simulated behavior:
    - NORMAL devices remain relatively stable.
    - WARNING devices fluctuate around warning levels.
    - CRITICAL devices can gradually deteriorate.
    """

    device_id = device["device_id"]

    base_temperature = device["temperature_c"]
    base_vibration = device["vibration_mm_s"]
    base_battery = device["battery_percent"]
    base_rssi = device["rssi_dbm"]

    # ----------------------------------------
    # Device-specific behavior
    # ----------------------------------------

    if device_id == "MOTOR_01":
        # Stable motor
        temperature = base_temperature + random.uniform(-1.0, 1.0)
        vibration = base_vibration + random.uniform(-0.2, 0.2)

    elif device_id == "MOTOR_02":
        # Warning-level motor with moderate fluctuations
        temperature = base_temperature + random.uniform(-1.5, 1.5)
        vibration = base_vibration + random.uniform(-0.4, 0.4)

    elif device_id == "MOTOR_07":
        # Deteriorating motor:
        # temperature and vibration slowly increase over time.
        temperature = (
            base_temperature
            + (step * 0.8)
            + random.uniform(-1.0, 1.0)
        )

        vibration = (
            base_vibration
            + (step * 0.15)
            + random.uniform(-0.25, 0.25)
        )

    elif device_id == "PUMP_03":
        # Critical pump with high vibration and unstable network.
        temperature = base_temperature + random.uniform(-2.0, 2.0)

        vibration = (
            base_vibration
            + random.uniform(-0.8, 0.8)
        )

    elif device_id == "HVAC_01":
        # Very stable HVAC unit.
        temperature = base_temperature + random.uniform(-0.5, 0.5)
        vibration = base_vibration + random.uniform(-0.1, 0.1)

    else:
        # Generic fallback behavior.
        temperature = base_temperature + random.uniform(-1.0, 1.0)
        vibration = base_vibration + random.uniform(-0.3, 0.3)

    # Battery slowly decreases over time.
    battery = base_battery - (step * 0.05) + random.uniform(-0.2, 0.2)

    # RSSI fluctuates around the baseline.
    rssi = base_rssi + random.uniform(-3, 3)

    return {
        "device_id": device_id,
        "device_type": device["device_type"],
        "location": device["location"],
        "temperature_c": round(max(0, temperature), 1),
        "vibration_mm_s": round(max(0, vibration), 1),
        "battery_percent": round(max(0, min(100, battery)), 1),
        "rssi_dbm": round(rssi),
        "status": device["status"],
        "timestamp": simulation_time.strftime("%Y-%m-%d %H:%M:%S"),
    }


def print_reading(reading):
    """Display a single IoT reading."""
    print(
        f"{reading['device_id']} | "
        f"Temp: {reading['temperature_c']} °C | "
        f"Vibration: {reading['vibration_mm_s']} mm/s | "
        f"Battery: {reading['battery_percent']}% | "
        f"RSSI: {reading['rssi_dbm']} dBm | "
        f"Status: {reading['status']} | "
        f"Time: {reading['timestamp']}"
    )


def main():
    devices = load_devices()

    # History is kept during the current simulator session.
    history = {device_id: [] for device_id in devices}

    step = 0
    simulation_time = datetime.now()

    print("========================================")
    print("   EdgeSense Guardian - IoT Simulator")
    print("========================================")
    print(f"Loaded devices: {len(devices)}")
    print()
    print("Simulation starts at step 0.")
    print()

    while True:
        print("Available devices:")

        for device_id, device in devices.items():
            print(
                f"  {device_id:8} | "
                f"{device['device_type']:22} | "
                f"{device['status']}"
            )

        print()
        print("Commands:")
        print("  <device_id>  Get one reading")
        print("  all          Get readings from all devices")
        print("  history      Show recent history")
        print("  next         Advance simulation time")
        print("  q            Quit")
        print()

        command = input("Enter command: ").strip().upper()

        if command == "Q":
            print("Simulator stopped.")
            break

        # ----------------------------------------
        # Advance simulation time
        # ----------------------------------------

        if command == "NEXT":
            step += 1
            simulation_time += timedelta(seconds=30)

            print()
            print(
                f"Simulation advanced to step {step} "
                f"({simulation_time.strftime('%Y-%m-%d %H:%M:%S')})."
            )
            print()

            continue

        # ----------------------------------------
        # Display all devices
        # ----------------------------------------

        if command == "ALL":
            print()
            print(f"Current IoT readings - step {step}")
            print("----------------------------------------")

            for device_id, device in devices.items():
                reading = simulate_reading(
                    device,
                    step,
                    simulation_time,
                )
                history[device_id].append(reading)
                print_reading(reading)

            print()
            continue

        # ----------------------------------------
        # Display history
        # ----------------------------------------

        if command == "HISTORY":
            print()

            for device_id, readings in history.items():
                print(f"{device_id}:")

                if not readings:
                    print("  No readings recorded yet.")
                else:
                    for reading in readings[-5:]:
                        print(
                            f"  {reading['timestamp']} | "
                            f"Temp={reading['temperature_c']} °C | "
                            f"Vibration={reading['vibration_mm_s']} mm/s"
                        )

                print()

            continue

        # ----------------------------------------
        # Display one device
        # ----------------------------------------

        if command not in devices:
            print()
            print(f"Unknown command or device: {command}")
            print()
            continue

        reading = simulate_reading(
            devices[command],
            step,
            simulation_time,
        )
        history[command].append(reading)

        print()
        print(f"Device reading - step {step}")
        print("----------------------------------------")

        print_reading(reading)
        print()


if __name__ == "__main__":
    main()
