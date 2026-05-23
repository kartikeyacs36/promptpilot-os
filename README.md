# 🚀 PromptPilot OS

### AI-Powered Developer Mission Control Terminal

A futuristic, terminal-based developer operating system where users manage "missions" instead of tasks. PromptPilot acts as your AI copilot, debugging assistant, and mission intelligence engine.

---

## 🌟 Core Features

- **Mission Engine:** Deploy and track coding missions with local JSON state persistence.
- **Productivity Intelligence:** Auto-generates analytics and focus heat-maps from your active missions.
- **GitHub Skill Radar:** Analyzes GitHub profiles via the Public REST API to generate heuristics and insights.
- **AI Debugging Advisor:** Integrated with local LLMs (Ollama) to act as a Senior Backend Mentor. Simply paste your stack trace and get actionable fixes!

---

## 🏗️ Architecture

PromptPilot OS is built with a professional, modular architecture to separate concerns:

```text
promptpilot_os/
├── main.py              # CLI Entrypoint & Menus
├── data/                # JSON Persistence Layer
├── logs/                # System application logs
├── core/                # Core configurations & logger setup
├── models/              # OOP Data Models (Mission)
├── services/            # Business Logic (MissionManager, AnalyticsEngine)
├── integrations/        # External API wrappers (GitHub)
├── ai/                  # AI debugging advisor (Ollama)
└── postman/             # API Testing workflow notes
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- [Ollama](https://ollama.com/) (For local AI debugging)

### Installation
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd promptpilot_os
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Mac/Linux
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the OS:
   ```bash
   python main.py
   ```

### Setting up the AI Debugger
Ensure you have pulled a local model using Ollama. By default, PromptPilot uses `llama3.2:3b-instruct-q8_0`:
```bash
ollama run llama3.2:3b-instruct-q8_0
```

---

## 🛠️ API & Testing Workflow
We strictly follow a Postman-first testing approach for API integrations. Check the `postman/` directory for detailed workflows before modifying API integrations.

---
*Built with Python, requests, and local AI.*
