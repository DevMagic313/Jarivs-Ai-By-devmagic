"""
Jarvis Configuration
Centralized configuration for all modules
"""

import os
from pathlib import Path
from dotenv import dotenv_values

# Base paths
PROJECT_ROOT = Path(__file__).parent
BACKEND_DIR = PROJECT_ROOT / "Backend"
FRONTEND_DIR = PROJECT_ROOT / "Frontend"
DATA_DIR = PROJECT_ROOT / "Data"
LOGS_DIR = DATA_DIR / "logs"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Load environment variables
env_var = dotenv_values(PROJECT_ROOT / ".env")

# API Keys
COHERE_API_KEY = env_var.get("COHERE_API_KEY", "")
GROQ_API_KEY = env_var.get("GROQ_API_KEY", "")

# Database paths
DATABASE_PATH = DATA_DIR / "jarvis.db"
MEMORY_CACHE_PATH = DATA_DIR / "memory_cache.json"
SCHEDULED_TASKS_PATH = DATA_DIR / "scheduled_tasks.json"

# Logging configuration
LOG_FILE = LOGS_DIR / "jarvis.log"
LOG_LEVEL = "INFO"
LOG_MAX_SIZE = 10 * 1024 * 1024  # 10MB
LOG_BACKUP_COUNT = 5

# TTS Configuration
TTS_VOICE = "en-GB-RyanNeural"
TTS_RATE = "+15%"
TTS_PITCH = "-5Hz"

# Confidence thresholds
CONFIDENCE_HIGH = 0.85      # Execute directly
CONFIDENCE_MEDIUM = 0.60    # Soft confirmation
CONFIDENCE_LOW = 0.40       # Hard confirmation required

# Security settings
WAKE_WORD = "jarvis"
PIN_ENABLED = False
PIN_HASH = None  # Set via security module
SENSITIVE_COMMANDS = ["delete", "shutdown", "restart", "send email", "payment", "transfer"]
MAX_FAILED_ATTEMPTS = 3
RATE_LIMIT_WINDOW = 60  # seconds
RATE_LIMIT_MAX = 30  # max commands per window

# Offline mode
CONNECTIVITY_CHECK_URL = "https://www.google.com"
CONNECTIVITY_CHECK_INTERVAL = 30  # seconds
OFFLINE_CACHE_SIZE = 100  # number of responses to cache

# Scheduler settings
SCHEDULER_TIMEZONE = "Asia/Karachi"  # Adjust to your timezone

# Model settings
USE_GROQ = True  # Use Groq for faster responses (when available)
GROQ_MODEL = "llama-3.3-70b-versatile"
COHERE_MODEL = "command-r"

# Plugin settings
PLUGINS_DIR = BACKEND_DIR / "Plugins"
AUTO_LOAD_PLUGINS = True
