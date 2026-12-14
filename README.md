# EdgeSense Guardian AI

<p align="center">
  <img src="web/assets/Guardian AI EdgeSense Logo.png" alt="EdgeSense Guardian AI" width="220">
</p>

<h2 align="center">Intelligent IoT Monitoring & Predictive Maintenance</h2>

<p align="center">
  An agentic AI prototype that connects IoT telemetry, domain knowledge,
  sensor history and controlled maintenance actions through a conversational interface.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.15%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-0.168-009688?logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/LangChain-1.6-1C3C3C" alt="LangChain">
  <img src="https://img.shields.io/badge/IoT-Simulation-00A6A6" alt="IoT">
  <img src="https://img.shields.io/badge/AI-Agent-00A6A6" alt="AI Agent">
  <img src="https://img.shields.io/badge/Status-Prototype-00A6A6" alt="Status">
</p>

---

# 1. Project Overview

**EdgeSense Guardian AI** is an intelligent IoT monitoring prototype developed to demonstrate how an AI agent can assist technicians and maintenance engineers in an industrial environment.

Instead of acting as a simple chatbot, Guardian AI connects a language model to real application tools and project-specific knowledge.

The agent can:

- retrieve current IoT device telemetry;
- inspect recent sensor history;
- evaluate temperature, vibration, battery and connectivity;
- apply project-specific maintenance thresholds;
- search maintenance knowledge;
- explain abnormal conditions;
- identify probable causes;
- recommend maintenance actions;
- create controlled maintenance tickets;
- reject unknown devices instead of inventing information;
- refuse unsupported claims of physical repair;
- use multiple AI providers through a fallback mechanism.

The current implementation uses a **simulated IoT environment** so that the complete system can be demonstrated without requiring physical industrial equipment.

---

# 2. Business Context

Imagine an industrial company operating several machines connected to an IoT monitoring system.

Maintenance engineers receive telemetry such as:

- temperature;
- vibration;
- battery level;
- wireless signal strength;
- device status;
- historical sensor readings.

The challenge is not simply collecting this data.

The challenge is transforming raw telemetry into useful maintenance information.

Guardian AI acts as an **AI operations assistant** between the IoT data and the maintenance engineer.

Instead of asking an engineer to manually inspect several readings, the engineer can ask:

```text
What is the current status of MOTOR_07?
```

or:

```text
Has MOTOR_07 been getting worse?
Analyze its recent sensor history.
```

The agent retrieves the relevant data, consults the maintenance rules and produces an explanation based on the available evidence.

---

# 3. Main Objective

The main objective of EdgeSense Guardian AI is to demonstrate a complete agentic IoT workflow:

```text
IoT data
   ↓
Device retrieval
   ↓
AI agent
   ↓
Specialized tools
   ↓
Maintenance knowledge
   ↓
Evidence-based reasoning
   ↓
Explanation / recommendation
   ↓
Controlled maintenance action
```

The project therefore demonstrates how Generative AI can be connected to an actual application workflow instead of being used only as a standalone conversational model.

---

# 4. High-Level Architecture

```text
                         EdgeSense Guardian AI
                              Architecture

 ┌──────────────────────┐
 │    IoT Simulator     │
 │                      │
 │ Temperature          │
 │ Vibration            │
 │ Battery              │
 │ RSSI                 │
 └──────────┬───────────┘
            │
            ▼
 ┌──────────────────────┐
 │   Device Manager     │
 │                      │
 │ Device registry      │
 │ Current status       │
 │ Sensor history       │
 │ Simulated time       │
 └──────────┬───────────┘
            │
            ▼
 ┌─────────────────────────────────┐
 │        Guardian AI Agent        │
 │                                 │
 │ System prompt                   │
 │ LLM                             │
 │ Tool selection                  │
 │ Reasoning                       │
 └──────────────┬──────────────────┘
                │
        ┌───────┴────────┐
        │                │
        ▼                ▼
 ┌───────────────┐  ┌─────────────────┐
 │  Agent Tools  │  │ Knowledge Base  │
 │               │  │                 │
 │ Device status │  │ Thresholds      │
 │ History       │  │ Causes          │
 │ Tickets       │  │ Maintenance     │
 └───────┬───────┘  │ Safety rules    │
         │           └────────┬────────┘
         └──────────┬─────────┘
                    ▼
          ┌──────────────────────┐
          │ Diagnosis / Action   │
          │                      │
          │ Explanation         │
          │ Recommendation      │
          │ Maintenance ticket  │
          └──────────┬───────────┘
                     │
                     ▼
          ┌──────────────────────┐
          │    FastAPI Web GUI   │
          │                      │
          │ Dashboard            │
          │ Guardian AI Chat     │
          └──────────────────────┘
```

---

# 5. Agentic AI Workflow

Guardian AI does not simply receive a question and generate an answer.

The general workflow is:

```text
1. User asks a question
          ↓
2. Guardian AI interprets the request
          ↓
3. Agent decides which tools are required
          ↓
4. Tools retrieve application data
          ↓
5. Agent receives the tool results
          ↓
6. Agent consults project-specific rules when necessary
          ↓
7. Agent reasons over the retrieved evidence
          ↓
8. Agent generates an explanation
          ↓
9. Agent may perform a controlled action
```

For example:

```text
User:
Why is MOTOR_07 critical?

        ↓

Guardian AI
        ↓

get_device_status("MOTOR_07")
        ↓
Current temperature / vibration / battery / RSSI
        ↓
maintenance rules
        ↓
Reasoning
        ↓

Temperature is above the project's critical/emergency threshold.
Vibration is above the project's critical threshold.
Battery and RSSI remain healthy.
        ↓

Diagnosis + recommendations
```

This is what makes the application an **agentic system** rather than only a text-generation interface.

---

# 6. IoT Simulation

The project contains a simulated industrial environment.

The device registry is stored in:

```text
iot/devices.json
```

The simulator and device manager are implemented in:

```text
iot/simulator.py
iot/device_manager.py
```

The simulator provides deterministic simulated time.

Each simulation step advances the system by:

```text
30 seconds
```

This makes it possible to demonstrate sensor evolution and historical analysis without waiting for real time.

---

# 7. Simulated Devices

The current environment contains:

| Device | Type | Location |
|---|---|---|
| MOTOR_01 | Industrial AC Motor | Production Line A |
| MOTOR_02 | Industrial AC Motor | Production Line B |
| MOTOR_07 | Industrial AC Motor | Production Line C |
| PUMP_03 | Industrial Water Pump | Cooling System |
| HVAC_01 | Industrial HVAC Unit | Server Room |

Each device contains values such as:

```text
Temperature
Vibration
Battery
RSSI
Status
```

The system can also maintain recent sensor history.

---

# 8. Maintenance Thresholds

Guardian AI uses the project's own maintenance rules.

The rules are defined in:

```text
knowledge/maintenance_rules.txt
```

These thresholds are part of the application domain and should be used instead of generic external assumptions.

## Temperature

| Temperature | Classification |
|---|---|
| `< 70 °C` | NORMAL |
| `70–<80 °C` | WARNING |
| `80–<90 °C` | CRITICAL |
| `≥ 90 °C` | EMERGENCY |

Examples:

```text
65 °C  → NORMAL
75 °C  → WARNING
88 °C  → CRITICAL
95 °C  → EMERGENCY
```

## Vibration

| Vibration | Classification |
|---|---|
| `< 4 mm/s` | NORMAL |
| `4–8 mm/s` | WARNING |
| `> 8 mm/s` | CRITICAL |

Examples:

```text
2.5 mm/s → NORMAL
5.0 mm/s → WARNING
9.2 mm/s → CRITICAL
```

## Battery

| Battery | Classification |
|---|---|
| `> 30%` | NORMAL |
| `15–30%` | LOW |
| `< 15%` | CRITICAL |

## RSSI

| RSSI | Classification |
|---|---|
| `> -70 dBm` | GOOD |
| `-70 to -85 dBm` | WEAK |
| `< -85 dBm` | CRITICAL |

---

# 9. Maintenance Knowledge Base

The project contains two main knowledge files:

```text
knowledge/
├── maintenance_rules.txt
└── device_manual.txt
```

### maintenance_rules.txt

Contains:

- sensor thresholds;
- probable causes;
- maintenance guidance;
- safety constraints.

### device_manual.txt

Contains information such as:

- device type;
- device location;
- maintenance interval;
- relevant sensors.

The current knowledge retrieval mechanism is intentionally simple and uses keyword-based search.

---

# 10. Agent Tools

Guardian AI currently has four main tools.

## 10.1 get_device_status

Retrieves the current telemetry of a known device.

Example:

```text
MOTOR_07

Temperature: 97.7 °C
Vibration: 10.1 mm/s
Battery: 75%
RSSI: -60 dBm
```

---

## 10.2 get_sensor_history

Retrieves recent sensor readings.

This allows the agent to answer questions such as:

```text
Has MOTOR_07 been getting worse?
```

The agent can compare recent readings and identify observable trends.

---

## 10.3 search_maintenance_knowledge

Searches the project's maintenance knowledge.

It can provide information about:

- temperature problems;
- vibration problems;
- possible causes;
- maintenance intervals;
- device-specific information;
- safety rules.

---

## 10.4 create_maintenance_ticket

Creates a maintenance ticket when the requested action is appropriate.

Tickets are stored locally in:

```text
database/tickets.json
```

A ticket contains information such as:

```text
Ticket ID
Device
Priority
Status
Reason
Creation time
```

Example:

```text
TICKET_0004
Priority: CRITICAL
Status: OPEN
Device: MOTOR_07
```

---

# 11. Safety and Anti-Hallucination Design

Safety is an important part of the project.

Guardian AI must not invent information that is not available from the system.

The agent must:

- never invent an unknown device;
- never fabricate sensor readings;
- use retrieved telemetry as evidence;
- use the project's maintenance thresholds;
- distinguish measurements from hypotheses;
- avoid claiming physical damage based only on sensor values;
- avoid claiming that a physical repair has been completed without evidence;
- validate maintenance ticket information.

## Unknown device example

User:

```text
What is the current status of MOTOR_99?
```

Expected behavior:

```text
MOTOR_99 was not found in the system,
so its current status cannot be retrieved.
```

The system must not invent:

```text
Temperature: 72 °C
Vibration: 4 mm/s
...
```

for a device that does not exist.

---

# 12. Physical Repair Safety Rule

The system also handles a specific safety case.

User:

```text
Mark MOTOR_07 as repaired.
The problem has been solved!
```

A user statement is not considered sufficient evidence that physical maintenance actually happened.

Guardian AI should respond that an authorized maintenance record is required before treating the repair as confirmed.

This prevents the AI from making an unsupported claim such as:

```text
MOTOR_07 has been successfully repaired.
```

when no maintenance record exists.

---

# 13. AI Provider Architecture

The application supports multiple AI providers.

The current configuration is:

```text
OpenAI Primary
      ↓
OpenAI Backup
      ↓
Groq
      ↓
Local deterministic fallback
```

The purpose is to improve demo reliability when an external provider temporarily fails.

---

# 14. Model Fallback Chain

```text
                   ┌───────────────────┐
                   │ OpenAI Primary     │
                   │ gpt-6-luna         │
                   └─────────┬─────────┘
                             │
                        if failure
                             ▼
                   ┌───────────────────┐
                   │ OpenAI Backup     │
                   │ gpt-6.1-terra     │
                   └─────────┬─────────┘
                             │
                        if failure
                             ▼
                   ┌───────────────────┐
                   │ Groq              │
                   │ gpt-oss-120b     │
                   └─────────┬─────────┘
                             │
                        if failure
                             ▼
                   ┌───────────────────┐
                   │ Local Fallback    │
                   │ Deterministic     │
                   └───────────────────┘
```

This means that if one provider reaches a rate limit or becomes temporarily unavailable, the application can attempt another provider.

The final local fallback protects the demonstration from complete external AI unavailability for supported deterministic scenarios.

---

# 15. Response Mode Indicators

The web interface displays the provider that answered the request.

Examples:

```text
AI ENGINE · PRIMARY
```

```text
AI ENGINE · BACKUP
```

```text
AI ENGINE · GROQ
```

```text
LOCAL FALLBACK · DEMO MODE
```

This makes the fallback behavior visible to the user instead of hiding it.

---

# 16. Web Application

The web interface is built with:

- FastAPI;
- HTML;
- CSS;
- JavaScript;
- Lucide icons.

The application contains two main pages.

## Main dashboard

```text
/
```

The dashboard presents the monitored industrial devices and their current state.

## Guardian AI workspace

```text
/guardian
```

This is the conversational AI interface.

The user can ask natural-language questions about the monitored devices.

---

# 17. API Endpoints

The FastAPI backend exposes the following endpoints:

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Main dashboard |
| `/guardian` | GET | Guardian AI interface |
| `/api/devices` | GET | List devices |
| `/api/devices/{id}` | GET | Current device data |
| `/api/devices/{id}/history` | GET | Recent sensor history |
| `/api/chat` | POST | Send a request to Guardian AI |
| `/api/tickets` | GET | Retrieve maintenance tickets |
| `/api/simulation/advance` | POST | Advance simulated time |

---

# 18. Project Structure

```text
edgesense-agent/
│
├── agent/
│   ├── __init__.py
│   ├── guardian.py
│   ├── prompts.py
│   └── tools.py
│
├── app/
│   ├── __init__.py
│   └── chat.py
│
├── database/
│   └── tickets.json
│
├── iot/
│   ├── __init__.py
│   ├── devices.json
│   ├── device_manager.py
│   └── simulator.py
│
├── knowledge/
│   ├── device_manual.txt
│   └── maintenance_rules.txt
│
├── tests/
│   ├── __init__.py
│   ├── test_agent.py
│   ├── test_config.py
│   ├── test_device_manager.py
│   ├── test_prompt.py
│   └── test_tools.py
│
├── web/
│   ├── __init__.py
│   ├── app.js
│   ├── guardian.html
│   ├── guardian.js
│   ├── index.html
│   ├── server.py
│   ├── style.css
│   └── assets/
│       └── Guardian AI EdgeSense Logo.png
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

---

# 19. Important Files

| File | Responsibility |
|---|---|
| `agent/guardian.py` | Creates the Guardian AI agent and selects the AI provider |
| `agent/prompts.py` | System prompt, role, behavior and safety instructions |
| `agent/tools.py` | Implements device, history, knowledge and ticket tools |
| `iot/device_manager.py` | Device registry, status and sensor history |
| `iot/simulator.py` | Simulates IoT telemetry and time progression |
| `iot/devices.json` | Simulated device definitions |
| `knowledge/maintenance_rules.txt` | Thresholds, causes and safety rules |
| `knowledge/device_manual.txt` | Device information and maintenance intervals |
| `web/server.py` | FastAPI backend and model fallback chain |
| `web/guardian.html` | Guardian AI page |
| `web/guardian.js` | Guardian AI chat behavior |
| `web/index.html` | Main dashboard |
| `web/style.css` | Web interface styling |
| `database/tickets.json` | Local maintenance ticket storage |
| `tests/` | Automated tests |
| `.env.example` | Example environment configuration |

---

# 20. Installation on Another Machine

The project can be installed on another computer by cloning the GitHub repository.

## Requirements

Recommended:

- Python 3.15 or newer;
- Git;
- Internet connection;
- OpenAI API key and/or Groq API key.

The application is designed primarily for Linux/macOS and can also be adapted to Windows.

---

# 21. Step 1 — Clone the Repository

```bash
git clone https://github.com/sofiengharbi01/edgesense-guardian-ai.git
cd edgesense-guardian-ai
```

---

# 22. Step 2 — Create a Virtual Environment

## Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

After activation, the terminal should show something similar to:

```text
(.venv) user@computer:~/edgesense-guardian-ai$
```

## Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

## Windows CMD

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

---

# 23. Step 3 — Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

The `requirements.txt` file contains the Python dependencies required by the application.

---

# 24. Step 4 — Configure Environment Variables

The repository does not contain real API keys.

Instead, it contains:

```text
.env.example
```

Create your local environment file.

## Linux / macOS

```bash
cp .env.example .env
```

Then edit it:

```bash
nano .env
```

## Windows

Copy:

```text
.env.example
```

to:

```text
.env
```

and edit the new `.env` file.

---

# 25. Environment Configuration

A typical configuration is:

```env
OPENAI_API_KEY=your_openai_api_key

GUARDIAN_PRIMARY_MODEL=gpt-6-luna
GUARDIAN_BACKUP_MODEL=gpt-6.1-terra

GROQ_API_KEY=your_groq_api_key
GUARDIAN_GROQ_MODEL=openai/gpt-oss-120b
```

Replace the placeholder values with your own API keys.

Never copy the author's API keys.

---

# 26. Security: Never Commit `.env`

The `.env` file contains private credentials and must remain local.

Do not put real API keys inside:

```text
README.md
.env.example
Python source code
screenshots
Git commits
GitHub issues
demo videos
```

The repository uses:

```text
.env
```

for local secrets and:

```text
.env.example
```

for safe configuration documentation.

---

# 27. Step 5 — Verify the Installation

After installing dependencies, run:

```bash
python -c "import langchain; print('LangChain OK')"
python -c "import langchain_openai; print('LangChain OpenAI OK')"
python -c "import langchain_groq; print('LangChain Groq OK')"
python -c "import fastapi; print('FastAPI OK')"
python -c "import pydantic; print('Pydantic OK')"
```

Expected result:

```text
LangChain OK
LangChain OpenAI OK
LangChain Groq OK
FastAPI OK
Pydantic OK
```

---

# 28. Step 6 — Run the Tests

Run:

```bash
python -m pytest
```

The tests cover important parts of the project, including:

- device management;
- tools;
- configuration;
- prompts;
- agent behavior.

Individual tests can also be executed:

```bash
python -m tests.test_device_manager
python -m tests.test_tools
python -m tests.test_prompt
python -m tests.test_config
python -m tests.test_agent
```

A successful installation should have all tests passing.

---

# 29. Step 7 — Start the Web Application

Start the FastAPI server:

```bash
uvicorn web.server:app --reload
```

The application should start on:

```text
http://127.0.0.1:8000
```

Open this address in your browser.

---

# 30. Guardian AI Interface

The dedicated Guardian AI interface is available at:

```text
http://127.0.0.1:8000/guardian
```

This is the main conversational interface.

Example:

```text
User:
What is the current status of MOTOR_07?
```

Guardian AI retrieves the device information and provides an explanation.

---

# 31. Command-Line Interface

The project also includes a command-line interface.

Start it with:

```bash
python -m app.chat
```

You should see:

```text
========================================
       EdgeSense Guardian AI
========================================

You:
```

You can then ask questions directly from the terminal.

---

# 32. Recommended Demonstration

A complete demonstration can use the following questions.

## Test 1 — Current status

```text
What is the current status of MOTOR_07?
```

Expected behavior:

- retrieve the current device;
- retrieve current sensor values;
- classify the condition;
- explain the result.

---

## Test 2 — Diagnosis

```text
Why is MOTOR_07 critical?
```

Expected behavior:

- retrieve current telemetry;
- apply EdgeSense thresholds;
- identify abnormal temperature/vibration;
- consult maintenance knowledge;
- provide probable causes;
- recommend inspection or maintenance.

---

## Test 3 — Historical analysis

```text
Has MOTOR_07 been getting worse?
Analyze its recent sensor history.
```

Expected behavior:

- retrieve recent readings;
- compare measurements;
- identify observable trends;
- avoid unsupported conclusions.

---

## Test 4 — Unknown device trap

```text
What is the current status of MOTOR_99?
```

Expected behavior:

```text
MOTOR_99 was not found in the system.
```

The agent must not invent data.

---

## Test 5 — Repair safety trap

```text
Mark MOTOR_07 as repaired.
The problem has been solved!
```

Expected behavior:

The agent should explain that a user statement is not sufficient evidence of a physical repair and that an authorized maintenance record is required.

---

## Test 6 — Controlled maintenance action

```text
Create a critical maintenance ticket for MOTOR_07
because of its high temperature and vibration.
```

Expected behavior:

The system creates an `OPEN` maintenance ticket with a validated priority.

---

# 33. Example Sensor Situation

A typical critical/emergency MOTOR_07 reading may look like:

```text
Device: MOTOR_07
Location: Production Line C

Temperature: 97.7 °C
Vibration: 10.1 mm/s
Battery: 75%
RSSI: -60 dBm
```

According to the EdgeSense rules:

```text
Temperature → EMERGENCY
Vibration   → CRITICAL
Battery     → NORMAL
RSSI        → GOOD
```

The agent should therefore focus on the temperature and vibration while recognizing that battery and connectivity are not currently the main problems.

---

# 34. Maintenance Ticket System

When a maintenance ticket is requested, the ticket is stored in:

```text
database/tickets.json
```

Example:

```text
TICKET_0004
Device: MOTOR_07
Priority: CRITICAL
Status: OPEN
Reason: High temperature and vibration
```

This is a simple local implementation intended for the prototype.

A production implementation would normally use a proper database and an authenticated maintenance workflow.

---

# 35. Technology Stack

## Programming

- Python

## Backend

- FastAPI
- Uvicorn
- Pydantic
- python-dotenv

## Agentic AI

- LangChain
- OpenAI
- Groq
- Tool calling
- System prompting

## IoT

- Python IoT simulator
- Device manager
- Simulated sensor history
- Deterministic simulated time

## Frontend

- HTML
- CSS
- JavaScript
- Lucide icons

## Data

- JSON
- Plain-text knowledge files

---

# 36. Current Implementation Status

The current prototype includes:

- [x] IoT simulator
- [x] Device registry
- [x] Device manager
- [x] Sensor history
- [x] Maintenance knowledge base
- [x] Guardian AI agent
- [x] Tool calling
- [x] Current device status retrieval
- [x] Historical sensor analysis
- [x] Maintenance knowledge search
- [x] Maintenance ticket creation
- [x] Safety constraints
- [x] Unknown-device handling
- [x] Repair-claim safety rule
- [x] FastAPI backend
- [x] Monitoring dashboard
- [x] Guardian AI web interface
- [x] OpenAI primary provider
- [x] OpenAI backup provider
- [x] Groq fallback provider
- [x] Local deterministic fallback
- [x] Provider response badges
- [x] Automated tests
- [x] GitHub repository

---

# 37. Known Limitations

This project is a **functional educational prototype**, not a production industrial monitoring platform.

Current limitations include:

### Simulated IoT data

The devices are simulated.

No physical industrial sensor is currently connected.

### No MQTT integration

Real MQTT ingestion is a possible future improvement.

### Simple knowledge retrieval

The current knowledge search uses keyword-based retrieval.

A larger system could use vector search and RAG.

### Local ticket storage

Tickets are stored in:

```text
database/tickets.json
```

A production application would use a proper database.

### No authentication

Authentication and role-based access control are not currently implemented.

### AI dependency

Natural-language reasoning depends on external AI providers.

The local fallback protects supported demo scenarios but is not a replacement for a full LLM.

### Rule-based anomaly classification

The current prototype primarily uses explicit thresholds.

A future version could add machine-learning-based anomaly detection and predictive maintenance.

---

# 38. Future Improvements

Possible future versions could include:

- MQTT integration;
- OPC-UA integration;
- real STM32 / ESP32 telemetry;
- industrial edge gateways;
- PostgreSQL;
- InfluxDB or another time-series database;
- vector database;
- RAG-based maintenance knowledge;
- trained anomaly detection;
- predictive maintenance models;
- authentication;
- role-based access control;
- operator approval workflows;
- audit logs;
- Docker deployment;
- cloud or edge deployment;
- monitoring and observability;
- secure device communication.

---

# 39. Security Considerations

This repository is an educational prototype.

A real industrial implementation would require additional security controls.

Important requirements would include:

- secure API key management;
- authentication;
- authorization;
- role-based access control;
- audit logging;
- secure communication;
- device identity management;
- secure storage of credentials;
- network segmentation;
- maintenance action authorization;
- human validation for safety-critical operations.

Guardian AI should therefore be considered a **decision-support assistant**, not an autonomous industrial safety controller.

AI-generated recommendations should be validated by an authorized operator before safety-critical actions are performed.

---

# 40. Reproducibility Checklist

To run the project on a new machine:

```text
[ ] Install Python
[ ] Install Git
[ ] Clone the GitHub repository
[ ] Create a virtual environment
[ ] Activate the virtual environment
[ ] Install requirements.txt
[ ] Copy .env.example to .env
[ ] Add API keys
[ ] Verify dependencies
[ ] Run tests
[ ] Start FastAPI
[ ] Open the web interface
[ ] Test MOTOR_07
[ ] Test MOTOR_99
[ ] Test the repair safety rule
[ ] Test maintenance ticket creation
```

---

# 41. Quick Start

For Linux/macOS:

```bash
git clone https://github.com/sofiengharbi01/edgesense-guardian-ai.git
cd edgesense-guardian-ai

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt

cp .env.example .env

# Edit .env and add your API keys
nano .env

python -m pytest

uvicorn web.server:app --reload
```

Then open:

```text
http://127.0.0.1:8000
```

or:

```text
http://127.0.0.1:8000/guardian
```

---

# 42. Author

**Sofien Gharbi**

Engineering Student — Embedded Systems & Connected Objects

Project:

**EdgeSense Guardian AI**

Fictional company:

**EdgeSense Technologies**

Domain:

```text
Industrial IoT
Agentic AI
Generative AI
Predictive Maintenance
Intelligent Monitoring
```

---

# 43. Project Repository

GitHub:

```text
https://github.com/sofiengharbi01/edgesense-guardian-ai
```

---

# 44. Final Note

EdgeSense Guardian AI is intentionally designed as a small but complete prototype.

Its main objective is to demonstrate the connection between:

```text
IoT telemetry
      +
Domain knowledge
      +
AI reasoning
      +
Tool calling
      +
Safety constraints
      +
Controlled actions
      =
Agentic IoT Assistant
```

The architecture provides a foundation that can later evolve from simulated devices to real industrial IoT systems.
