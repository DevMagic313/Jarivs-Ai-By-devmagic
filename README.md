# 🤖 J.A.R.V.I.S - Personal AI Desktop Assistant

**Just A Rather Very Intelligent System**

A feature-rich, Iron Man-inspired AI assistant for Windows built with Python and PyQt5. JARVIS provides voice interaction, intelligent command processing, real-time web search, image generation, system automation, and a stunning HUD-style GUI.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## 📋 Table of Contents

- [Features](#-features)
- [Architecture Overview](#-architecture-overview)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Running JARVIS](#-running-jarvis)
- [Project Structure](#-project-structure)
- [Module Details](#-module-details)
- [Supported Commands](#-supported-commands)
- [Troubleshooting](#-troubleshooting)

---

## ✨ Features

### Core Capabilities
- **🎙️ Voice Recognition** – Offline speech-to-text using Vosk
- **🔊 Natural Text-to-Speech** – Microsoft Edge TTS with configurable voices
- **🧠 AI-Powered Conversations** – Groq (fast) and Cohere (fallback) LLM integration
- **🔍 Realtime Web Search** – Google search with AI summarization
- **🖼️ Image Generation** – Free image generation via Pollinations API
- **⚙️ System Automation** – Open apps, websites, control volume, manage files

### Intelligence Features
- **Conversation Context** – Remembers recent exchanges and resolves references ("open it", "delete that")
- **Emotion Detection** – Adapts responses based on detected user emotions
- **Multi-Language Support** – Understands Urdu and English, responds in user's language
- **Memory System** – Persistent SQLite storage for user profile and preferences
- **Intent Classification** – Distinguishes between questions, commands, and casual conversation
- **Compound Commands** – Handles complex requests like "create folder MyApp and open it in VS Code"

### Security & Safety
- **Permission Levels** – Confirmation required for destructive actions
- **Session Lock** – Security controls for sensitive operations
- **Audit Logging** – Tracks all system actions
- **Rate Limiting** – Prevents command flooding

### Premium GUI
- **Iron Man HUD Interface** – Futuristic glassmorphic design
- **Arc Reactor Animation** – Status-reactive core display
- **Activity Timeline** – Visual history of actions
- **Microphone Button** – One-click voice input with visual feedback
- **System Diagnostics** – Pre-startup health check panel

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         Main.py (Entry Point)                   │
│              - Orchestrates all modules                         │
│              - process_query() handles all user input           │
└─────────────────────────────────────────────────────────────────┘
                              │
            ┌─────────────────┼─────────────────┐
            ▼                 ▼                 ▼
    ┌───────────────┐  ┌───────────────┐  ┌───────────────┐
    │   Frontend    │  │    Backend    │  │     Data      │
    │   (GUI.py)    │  │   (Modules)   │  │   (SQLite)    │
    └───────────────┘  └───────────────┘  └───────────────┘
            │                 │
            │     ┌───────────┴───────────┐
            │     ▼                       ▼
            │  ┌──────────────┐    ┌──────────────┐
            │  │    Core/     │    │   Search/    │
            │  │  (30+ mods)  │    │  (Engine)    │
            │  └──────────────┘    └──────────────┘
            │
    ┌───────┴───────────────────────────────────┐
    │                      │                     │
    ▼                      ▼                     ▼
┌─────────┐         ┌─────────────┐        ┌─────────────┐
│ widgets │         │ animations  │        │ hud_comps   │
└─────────┘         └─────────────┘        └─────────────┘
```

---

## 📦 Prerequisites

### System Requirements
- **Operating System**: Windows 10/11
- **Python**: 3.10 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Microphone**: For voice input (optional)
- **Internet**: Required for AI features and web search

### API Keys Required
You'll need free API keys from:
1. **Groq** (Primary AI) – https://console.groq.com/
2. **Cohere** (Fallback AI) – https://dashboard.cohere.com/

---

## 🚀 Installation

### Step 1: Clone or Download the Repository
```bash
git clone https://github.com/your-repo/jarvis-ai.git
cd "Jarvis By DevMagic"
```

### Step 2: Create Virtual Environment
```bash
python -m venv .venv
```

### Step 3: Activate Virtual Environment
```bash
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# Windows CMD
.\.venv\Scripts\activate.bat
```

### Step 4: Install Dependencies
```bash
pip install -r Requirements.txt
```

### Additional Dependencies (May Be Needed)
```bash
# For speech recognition
pip install vosk sounddevice numpy

# For system monitoring
pip install psutil

# For web automation
pip install selenium webdriver-manager
```

---

## ⚙️ Configuration

### Step 1: Create Environment File
Create or edit the `.env` file in the project root:

```env
COHERE_API_KEY = your_cohere_api_key_here
GROQ_API_KEY = your_groq_api_key_here
```

### Step 2: Review Configuration (Optional)
Edit `config.py` to customize:

```python
# Voice settings
TTS_VOICE = "en-GB-RyanNeural"    # Default voice (British male)
TTS_RATE = "+15%"                  # Speech speed
TTS_PITCH = "-5Hz"                 # Voice pitch

# AI Model settings
GROQ_MODEL = "llama-3.3-70b-versatile"
COHERE_MODEL = "command-r"

# Timezone (for reminders)
SCHEDULER_TIMEZONE = "Asia/Karachi"

# Security
SENSITIVE_COMMANDS = ["delete", "shutdown", "restart"]
MAX_FAILED_ATTEMPTS = 3
```

### Step 3: Speech Recognition Model
On first run, JARVIS will automatically download the Vosk speech model (~50MB).

---

## ▶️ Running JARVIS

### GUI Mode (Default) – Recommended
```bash
python Main.py
```
or
```bash
python Main.py --mode gui
```

### Voice Mode (CLI with Voice)
```bash
python Main.py --mode voice
```

### Text Mode (CLI without Voice)
```bash
python Main.py --mode text
```

### Skip Health Check
```bash
python Main.py --skip-health-check
```

---

## 📁 Project Structure

```
Jarvis By DevMagic/
│
├── Main.py                      # 🎯 Entry point - orchestrates everything
├── config.py                    # ⚙️ Centralized configuration
├── Requirements.txt             # 📦 Python dependencies
├── .env                         # 🔑 API keys (create this!)
├── verify_upgrade.py            # ✅ Module verification utility
│
├── Backend/                     # 🧠 Core functionality
│   ├── Model.py                 # Decision-making model (routes queries)
│   ├── Chatbot.py               # Conversational AI (Groq/Cohere)
│   ├── Automation.py            # System automation (apps, files, web)
│   ├── TextToSpeech.py          # Speech synthesis (Edge TTS)
│   ├── SpeechToText.py          # Voice recognition (Vosk + sounddevice)
│   ├── ImageGeneration.py       # AI image generation (Pollinations)
│   ├── RealtimeSearchEngine.py  # Web search with AI summary
│   │
│   ├── Core/                    # 🔧 Intelligence modules (30+ files)
│   │   ├── memory.py            # Persistent SQLite memory
│   │   ├── context.py           # Conversation context management
│   │   ├── emotion.py           # Emotion detection from text
│   │   ├── intent_classifier.py # Classifies user intent type
│   │   ├── permissions.py       # Action permission levels
│   │   ├── language_processor.py# Multi-language support
│   │   ├── task_planner.py      # Compound command handling
│   │   ├── system_awareness.py  # System status, file operations
│   │   ├── scheduler.py         # Reminders and scheduled tasks
│   │   ├── health_check.py      # Pre-startup diagnostics
│   │   ├── ...                  # (and many more)
│   │
│   ├── Search/                  # 🔍 Advanced search engine
│   │   ├── engine.py            # Search orchestration
│   │   ├── smart_search.py      # Query optimization
│   │   ├── summarizer.py        # AI content summarization
│   │   └── content_extractor.py # Web page parsing
│   │
│   └── Plugins/                 # 🔌 Plugin system
│       ├── base.py              # Plugin base class
│       ├── loader.py            # Plugin loader
│       ├── weather/             # Weather plugin
│       └── reminders/           # Reminders plugin
│
├── Frontend/                    # 🎨 User interface
│   ├── GUI.py                   # Main PyQt5 HUD interface
│   ├── styles.py                # CSS-like style definitions
│   ├── animations.py            # PyQt animation classes
│   ├── widgets.py               # Custom UI widgets
│   ├── hud_components.py        # HUD overlay elements
│   ├── activity_timeline.py     # Activity history panel
│   │
│   ├── Files/                   # UI data files
│   │   └── *.data               # Status and state files
│   │
│   └── Graphics/                # UI assets (icons, images)
│
├── Data/                        # 💾 Runtime data
│   ├── jarvis.db                # SQLite database (memory)
│   ├── Status.data              # Current status state
│   ├── Responses.data           # Latest response cache
│   ├── Mic.data                 # Microphone status
│   ├── logs/                    # Log files
│   │   └── jarvis.log
│   ├── speech.mp3               # TTS audio cache
│   └── vosk-model-small-en-us-0.15/  # Speech recognition model
│
└── Generated_Images/            # 🖼️ AI-generated images output
```

---

## 📖 Module Details

### Main.py
The orchestration layer that:
- Processes all user queries through `process_query()`
- Routes tasks via the Decision Model
- Manages conversation context, emotions, and permissions
- Initializes all Phase 4 autonomous modules on startup

### Backend/Model.py (Decision Model)
Routes user queries to appropriate handlers. Categories include:
- `general` – Conversations, greetings
- `realtime` – Web search required
- `open/close` – Application control
- `play` – Music playback
- `generate image` – AI images
- `write` – Type content in apps
- `create folder/file` – File system operations
- `system status` – CPU/RAM/Disk info
- `remember` – Save user info
- `exit` – End session

### Backend/Chatbot.py
Conversational AI with:
- Groq (primary, faster)
- Cohere (fallback)
- Memory integration for personalized responses
- Context-aware conversation history

### Backend/Automation.py
System control functions:
- Open/close applications
- Create folders and files
- Write text using keyboard simulation
- Play music on YouTube
- Google/YouTube search
- Volume control
- Chrome profile management

### Backend/Core/ (Intelligence Layer)

| Module | Purpose |
|--------|---------|
| `memory.py` | SQLite-backed persistent storage |
| `context.py` | Session conversation tracking |
| `emotion.py` | Text-based emotion detection |
| `intent_classifier.py` | Distinguishes command types |
| `permissions.py` | Safe/destructive action levels |
| `language_processor.py` | Multi-language (EN/UR) |
| `task_planner.py` | Compound command parsing |
| `system_awareness.py` | System monitoring, screenshots |
| `scheduler.py` | Reminders and timed tasks |
| `health_check.py` | Startup diagnostics |
| `proactive_engine.py` | Proactive suggestions |
| `security.py` | PIN verification |
| `audit_log.py` | Action logging |

### Frontend/GUI.py
PyQt5-based HUD interface featuring:
- `ArcReactor` – Animated center element
- `MicrophoneButton` – Voice activation
- `ChatBubble` – Glassmorphic messages
- `DiagnosticsDialog` – Health check panel
- `ActivityTimeline` – Action history
- Status indicators with animations

---

## 🗣️ Supported Commands

### General
```
"Hello" / "Hi Jarvis"
"How are you?"
"What's my name?" (if you've told Jarvis)
```

### Application Control
```
"Open Chrome"
"Close Notepad"
"Open VS Code"
"Open Spotify"
```

### Web Operations
```
"Search for Python tutorials"
"Play Imagine Dragons on YouTube"
"Open GitHub"
```

### Realtime Information
```
"What's the weather in Lahore?"
"Who is the current president of USA?"
"Latest news about technology"
```

### File Operations
```
"Create a folder called MyProject on desktop"
"Create file index.html in MyProject"
"Delete the folder test"
"Open recycle bin"
```

### System
```
"What's my system status?"
"Mute" / "Unmute"
"Volume up" / "Volume down"
```

### Image Generation
```
"Generate an image of a futuristic city"
"Create a picture of a cyberpunk robot"
```

### Writing & Content
```
"Open Notepad and write Hello World"
"Write an email about meeting tomorrow"
```

### Memory
```
"My name is DevMagic"
"Remember that I like Python"
```

### Compound Commands
```
"Create folder MyApp on desktop and open it in VS Code"
"Open Chrome and search for machine learning"
```

### Reminders
```
"Remind me to call Ahmed at 5 PM"
"Set a reminder for tomorrow morning"
```

---

## 🔧 Troubleshooting

### Issue: "No API available"
**Solution**: Ensure your `.env` file has valid API keys:
```env
COHERE_API_KEY = your_key_here
GROQ_API_KEY = your_key_here
```

### Issue: Speech recognition not working
**Solutions**:
1. Check microphone permissions in Windows Settings
2. Ensure the Vosk model downloaded correctly in `Data/vosk-model-small-en-us-0.15/`
3. Try running in text mode first: `python Main.py --mode text`

### Issue: PyQt5 import errors
**Solution**:
```bash
pip install PyQt5 PyQt5-Qt5 PyQt5-sip
```

### Issue: AppOpener crashes on import
**Solution**: Delete the corrupted cache:
```python
# The module auto-repairs on next import, or manually delete:
# C:\Users\<user>\AppData\Local\AppOpener\applications.json
```

### Issue: Edge TTS not speaking
**Solutions**:
1. Ensure internet connection
2. Check if `edge-tts` is installed: `pip install edge-tts`
3. Try a different voice in `config.py`

### Issue: Selenium/Chrome errors
**Solution**:
```bash
pip install selenium webdriver-manager
# Chrome must be installed on your system
```

### Issue: Health check fails
Run with skip flag temporarily:
```bash
python Main.py --skip-health-check
```
Then investigate specific failing modules.

---

## 🧪 Testing Individual Modules

Most modules have self-test code at the bottom. Run directly to test:

```bash
# Test speech recognition
python Backend/SpeechToText.py

# Test text-to-speech
python Backend/TextToSpeech.py

# Test decision model
python Backend/Model.py

# Test chatbot
python Backend/Chatbot.py

# Test realtime search
python Backend/RealtimeSearchEngine.py
```

---

## 🎨 Customization

### Change Voice
Edit `config.py`:
```python
TTS_VOICE = "en-US-GuyNeural"  # American male
# or
TTS_VOICE = "en-GB-SoniaNeural"  # British female
```

### Add Application Shortcuts
Edit `Backend/Automation.py` → `APP_MAPPINGS`:
```python
APP_MAPPINGS = {
    "myapp": "My Application Name",
    ...
}
```

### Add Website Shortcuts
Edit `Backend/Automation.py` → `WEBSITE_MAPPINGS`:
```python
WEBSITE_MAPPINGS = {
    "stackoverflow": "https://stackoverflow.com",
    ...
}
```

---

## 📝 Development Notes

### Phase Structure
The codebase follows a phased development approach:
- **Phase 3**: Context, Emotion, Clarification
- **Phase 4**: Autonomous modules (observer, proactive, patterns)
- **Phase 5**: Compound prompts, Multi-language
- **Phase 6**: Intent classification
- **Phase 7**: Memory persistence, System awareness

### Adding New Commands
1. Add category to `Backend/Model.py` → `DECISION_PROMPT`
2. Add handler in `Main.py` → `process_task()`
3. Implement function in `Backend/Automation.py` or new module

---

## 📜 License

This project is open-source. Feel free to modify and enhance!

---

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request

---

## 👨‍💻 Author

**DevMagic**

---

*"Good evening, sir. I am J.A.R.V.I.S., your personal AI assistant. How may I help you today?"* 🎙️
