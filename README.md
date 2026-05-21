# Felix AI Assistant 🎙️

A Python-based desktop voice assistant that listens to voice commands and executes various system and web-based tasks. Felix can open applications, perform web searches, control system operations, and respond to user queries.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Supported Commands](#supported-commands)
- [How It Works](#how-it-works)
- [Lessons Learned](#lessons-learned)
- [Architecture](#architecture)
- [Future Enhancements](#future-enhancements)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

---

## Features

✨ **Core Capabilities:**
- 🎤 Real-time voice input processing using Google Speech Recognition
- 🔊 Text-to-speech output with customizable voice settings
- 🖥️ Application launching (Chrome, Visual Studio Code)
- 🌐 Web browsing (Google, YouTube)
- 🔍 Google search functionality
- 💻 System control (shutdown, restart)
- 🎯 Intent-based command processing
- 🛡️ Robust error handling and validation
- 🔄 Cross-module communication architecture

---

## Project Structure

```
AI Assistant in Python/
├── main.py                          # Entry point - main application loop
├── requirements.txt                 # Python dependencies
├── validate_application.py          # Comprehensive test suite
├── test_commands.py                 # Quick command processing test
├── VALIDATION_REPORT.md             # Detailed validation report
│
├── brain/
│   ├── __init__.py
│   └── intent_engine.py             # Command parsing and routing
│
├── commands/
│   ├── __init__.py
│   ├── apps.py                      # Application launching
│   ├── system.py                    # System operations (shutdown/restart)
│   └── web.py                       # Web browsing and search
│
├── config/
│   ├── __init__.py
│   └── settings.py                  # Configuration constants
│
└── speech/
    ├── __init__.py
    ├── listener.py                  # Voice input processing
    └── speaker.py                   # Text-to-speech output
```

---

## Installation

### Prerequisites

- **Python 3.8+** (tested with Python 3.14.2)
- **Windows OS** (uses Windows-specific commands)
- **Microphone** (for voice input)
- **Internet Connection** (for Google Speech Recognition API)
- **Speakers/Audio Output** (for text-to-speech)

### Step 1: Clone or Extract Project

```bash
cd "c:\Users\PC\Desktop\Development\AI Assistant in Python"
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

**Dependencies:**
- `SpeechRecognition` (3.10.0) - Speech recognition library
- `pyttsx3` (2.90) - Text-to-speech engine
- `requests` - HTTP library (for SpeechRecognition)
- `comtypes`, `pypiwin32`, `pywin32` - Windows audio support

### Step 3: Verify Installation

```bash
python validate_application.py
```

Expected output: "✓ ALL TESTS PASSED - APPLICATION IS READY TO USE!"

---

## Usage

### Running the Application

```bash
python main.py
```

The assistant will:
1. Print: "Felix Assistant initialized successfully"
2. Enter listening mode with "Listening..."
3. Process your voice command
4. Execute the corresponding action
5. Return to listening mode

### Quick Test

Test command processing without microphone:

```bash
python test_commands.py
```

### Validation Suite

Run comprehensive tests:

```bash
python validate_application.py
```

---

## Supported Commands

### Application Management
- **"open chrome"** → Opens Google Chrome
- **"open code"** → Opens Visual Studio Code

### Web Operations
- **"open google"** → Opens Google homepage
- **"open youtube"** → Opens YouTube
- **"search for [query]"** → Searches Google for the query
  - Example: "search for python tutorials"

### System Control
- **"shutdown computer"** → Initiates computer shutdown (5 second delay)
- **"restart computer"** → Initiates computer restart (5 second delay)

### Conversational
- **"hello"** → Responds: "Hello Felix"
- **"who are you"** → Responds: "I am your desktop voice assistant"
- **"exit"** → Says goodbye and closes the application

### Error Handling
- **Unrecognized commands** → Responds: "I did not understand the command"
- **Empty queries** → Provides feedback on missing search terms

---

## How It Works

### 1. **Voice Input Pipeline**

```
User (Voice Command)
        ↓
   Microphone
        ↓
   speech/listener.py
        ↓
   Google Speech Recognition API
        ↓
   Text Command
```

**Process:**
- Captures audio from microphone
- Adjusts for ambient noise (1 second calibration)
- Converts speech to text using Google's API
- Normalizes text (lowercase, whitespace trimming)
- Returns command string

### 2. **Command Processing**

```
Text Command
        ↓
   brain/intent_engine.py
        ↓
   Pattern Matching (keyword detection)
        ↓
   Route to Command Module
        ↓
   Execute Action
```

**Process:**
- Validates command is not empty
- Converts to lowercase for consistency
- Matches against predefined patterns
- Routes to appropriate command module
- Executes action with error handling

### 3. **Command Execution**

```
Intent Engine
        ↓
   ├── commands/apps.py (application launching)
   ├── commands/web.py (web operations)
   ├── commands/system.py (system control)
   └── speech/speaker.py (voice feedback)
        ↓
   User receives feedback
```

### 4. **Voice Output Pipeline**

```
Text Response
        ↓
   speech/speaker.py
        ↓
   pyttsx3 Engine
        ↓
   Text-to-Speech Processing
        ↓
   Speaker Audio Output
```

**Process:**
- Prints response to console
- Feeds text to pyttsx3 engine
- Applies voice settings (rate: 170 WPM, volume: 1.0)
- Outputs audio through speakers

### Configuration Flow

```
config/settings.py
        ↓
   ├── speech/speaker.py (voice settings)
   ├── brain/intent_engine.py (wake word, modes)
   └── main.py (app configuration)
```

---

## Lessons Learned

### 1. **Package Structure is Critical**

**Learning:** Python packages require `__init__.py` files to be recognized as importable modules.

**Impact:** Initial development had import errors until `__init__.py` was added to all subdirectories.

**Takeaway:** Always ensure proper package structure early in development to avoid import issues.

```python
# Without __init__.py - ImportError
from brain.intent_engine import process_command  # ❌ Fails

# With __init__.py - Works
from brain.intent_engine import process_command  # ✓ Works
```

### 2. **Environment Independence Through Dynamic Resolution**

**Learning:** Hardcoding user-specific paths breaks across different systems and user accounts.

**Problem:** VS Code path was hardcoded to a specific user's installation directory:
```python
# ❌ Bad - User and machine specific
VSCODE_PATH = r"C:\Users\DESKTOP-26A9125\AppData\Local\Programs\Microsoft VS Code\Code.exe"
```

**Solution:** Implemented multi-strategy dynamic path resolution:
```python
# ✓ Good - System independent
vscode_paths = [
    r"C:\Program Files\Microsoft VS Code\Code.exe",
    r"C:\Program Files (x86)\Microsoft VS Code\Code.exe",
]

# Check common locations
for path in vscode_paths:
    if os.path.exists(path):
        vscode_path = path
        break

# Fall back to PATH search
if not vscode_path:
    vscode_path = shutil.which("code")
```

**Takeaway:** Always use configuration-driven, environment-aware code for production applications.

### 3. **Specific Exception Handling Over Generic Catches**

**Learning:** Generic exception handlers mask the actual problem and make debugging harder.

**Problem:** Original error handling caught all exceptions the same way:
```python
# ❌ Bad - Can't distinguish between error types
try:
    audio = listener.listen(source)
    command = listener.recognize_google(audio)
except Exception as e:
    print("Error:", e)  # Unhelpful for debugging
```

**Solution:** Implemented specific exception handling:
```python
# ✓ Good - Clear error types and diagnostics
try:
    audio = listener.listen(source, timeout=5)
    command = listener.recognize_google(audio)
except sr.UnknownValueError:
    print("Error: Could not understand audio")
except sr.RequestError as e:
    print(f"API Error: {e}")
except sr.Timeout:
    print("Error: Listening timed out")
except Exception as e:
    print(f"Unexpected error: {type(e).__name__}: {e}")
```

**Takeaway:** Specific exceptions provide better diagnostics, user feedback, and debugging information.

### 4. **Input Validation and Normalization**

**Learning:** Untrimmed or unnormalized input causes unexpected behavior.

**Problems Found:**
- Search queries with leading/trailing spaces
- Commands with mixed case not matching patterns
- Empty search queries causing malformed URLs

**Solutions Applied:**
```python
# Normalize input
command = command.strip().lower()

# Validate empty queries
query = command.replace("search for", "").strip()
if not query:
    talk("Please specify what you want to search for")
    return
```

**Takeaway:** Always sanitize and validate user input at entry points and before processing.

### 5. **Dependency Management is Essential**

**Learning:** Explicit dependency documentation prevents runtime failures.

**Issue:** Missing `requirements.txt` file meant no clear record of dependencies.

**Solution:** Created comprehensive requirements file:
```
SpeechRecognition==3.10.0
pyttsx3==2.90
```

**Takeaway:** Always maintain `requirements.txt` or equivalent for Python projects. Use specific versions for reproducibility.

### 6. **Error Recovery and Graceful Degradation**

**Learning:** Systems should continue operating despite partial failures.

**Implementation:**
```python
# Graceful app launching with fallback
try:
    chrome_path = find_chrome()
    os.startfile(chrome_path)
except Exception as e:
    talk("Chrome not found on this system")
    print(f"Error: {e}")
    # Continue running, don't crash
```

**Takeaway:** Implement try-catch blocks around critical operations. Provide user feedback for failures instead of crashing.

### 7. **Module Cohesion and Separation of Concerns**

**Learning:** Well-organized module structure makes code maintainable and testable.

**Architecture:**
- `speech/` - I/O operations
- `commands/` - Action execution
- `brain/` - Logic and routing
- `config/` - Configuration management

**Benefit:** Each module has a single responsibility, making testing and debugging easier.

**Takeaway:** Organize code by functional domains. This improves reusability and testability.

### 8. **Testing Throughout Development**

**Learning:** Comprehensive testing catches issues early and ensures integration.

**Tests Created:**
- `validate_application.py` - Full integration test suite
- `test_commands.py` - Quick functionality tests

**Benefits:**
- Catches import errors immediately
- Verifies module communication
- Validates error handling
- Documents expected behavior

**Takeaway:** Write tests alongside features. They serve as both validation and documentation.

### 9. **Defensive Programming**

**Learning:** Assume things can fail and handle gracefully.

**Examples:**
```python
# Check if voices available before using
voices = engine.getProperty('voices')
if voices:
    engine.setProperty('voice', voices[0].id)

# Add timeout to prevent hanging
audio = listener.listen(source, timeout=5)

# Validate command before processing
if not command:
    return
```

**Takeaway:** Add safeguards against edge cases and potential failures.

### 10. **Documentation and Maintainability**

**Learning:** Good documentation makes code understandable months later.

**Documentation Created:**
- Clear module organization
- Inline comments explaining logic
- Test files demonstrating usage
- Comprehensive README with examples
- Validation report documenting fixes

**Takeaway:** Code is read more often than written. Invest in clear documentation.

---

## Architecture

### System Design

```
┌─────────────────────────────────────────────┐
│         User (Voice Input)                  │
└────────────────┬────────────────────────────┘
                 │
     ┌───────────▼────────────┐
     │  speech/listener.py    │
     │  (Voice → Text)        │
     └───────────┬────────────┘
                 │
     ┌───────────▼────────────────────┐
     │  brain/intent_engine.py        │
     │  (Pattern Matching & Routing)  │
     └───────────┬────────────────────┘
                 │
        ┌────────┴────────┬─────────────┬──────────────┐
        │                 │             │              │
   ┌────▼──┐      ┌──────▼──┐   ┌─────▼──┐   ┌──────▼──┐
   │ apps  │      │  system │   │  web   │   │ speaker │
   │       │      │         │   │        │   │         │
   │Chrome │      │Shutdown │   │Google  │   │Text→    │
   │VS Code│      │Restart  │   │YouTube │   │Speech   │
   └───────┘      └─────────┘   │Search  │   └────┬────┘
                                 └────────┘        │
                                                   │
                          ┌────────────────────────▼──┐
                          │   User (Voice Output)     │
                          └───────────────────────────┘
```

### Data Flow

1. **Input Stage**: Voice → Text conversion
2. **Processing Stage**: Command parsing and intent detection
3. **Execution Stage**: Action execution with error handling
4. **Output Stage**: Feedback via text and voice

### Module Dependencies

```
main.py
  ├── speech/listener.py (voice input)
  ├── speech/speaker.py (voice output)
  └── brain/intent_engine.py (command processing)
       ├── commands/apps.py
       ├── commands/system.py
       ├── commands/web.py
       └── speech/speaker.py
            └── config/settings.py
```

---

## Future Enhancements

### Phase 1: Core Improvements (High Priority)

#### 1.1 Wake Word Detection
- **Goal:** Activate assistant only on "Hey Felix" or similar
- **Implementation:** Use `pocketsphinx` for offline wake word detection
- **Benefit:** Reduces unnecessary listening and processing

```python
# Example enhancement
if "jarvis" in command:
    process_command(command.replace("jarvis", ""))
```

#### 1.2 Graceful Shutdown
- **Goal:** Handle Ctrl+C interrupts properly
- **Implementation:** Add signal handlers and cleanup

```python
import signal

def signal_handler(sig, frame):
    talk("Goodbye, shutting down gracefully")
    exit(0)

signal.signal(signal.SIGINT, signal_handler)
```

#### 1.3 Command History & Logging
- **Goal:** Log all commands and results for debugging
- **Implementation:** Add SQLite database or JSON file logging

```python
import logging
import json

logging.basicConfig(
    filename='assistant_log.log',
    level=logging.INFO,
    format='%(asctime)s - %(command)s - %(result)s'
)
```

### Phase 2: Intelligence (Medium Priority)

#### 2.1 Natural Language Processing
- **Goal:** Understand varied phrasing of commands
- **Implementation:** Use spaCy or NLTK for NLP

```python
# Current: "search for python" only
# Future: "search google for python", "find info on python", etc.
```

#### 2.2 AI-Powered Responses
- **Goal:** Generate intelligent responses beyond templates
- **Implementation:** Integrate OpenAI API or Hugging Face models

```python
# Example: Use GPT for context-aware responses
from openai import OpenAI

response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": command}]
)
```

#### 2.3 Context Awareness
- **Goal:** Remember previous commands and conversation context
- **Implementation:** Add conversation history tracking

```python
class ConversationContext:
    def __init__(self):
        self.history = []
        self.current_topic = None
    
    def add_exchange(self, command, response):
        self.history.append((command, response))
```

### Phase 3: Extensibility (Medium Priority)

#### 3.1 Plugin System
- **Goal:** Allow custom command modules
- **Implementation:** Dynamic module loading

```python
# Load plugins from commands/ directory
import importlib
import os

def load_plugins():
    for file in os.listdir('commands'):
        if file.endswith('.py'):
            module = importlib.import_module(f'commands.{file[:-3]}')
            register_commands(module)
```

#### 3.2 Configuration Management
- **Goal:** Store settings in JSON/YAML files
- **Implementation:** Replace hardcoded config with file-based

```python
# config.json
{
    "voice_rate": 170,
    "voice_volume": 1.0,
    "wake_word": "jarvis",
    "enable_wake_word": false,
    "timeout": 5
}
```

#### 3.3 Command Customization
- **Goal:** Allow users to define custom commands
- **Implementation:** YAML-based command definition

```yaml
# custom_commands.yaml
commands:
  - name: "open email"
    action: "open_app"
    app: "outlook.exe"
    response: "Opening Outlook"
```

### Phase 4: Advanced Features (Lower Priority)

#### 4.1 Multi-Language Support
- **Goal:** Support English, Spanish, French, etc.
- **Implementation:** Language detection and translation

#### 4.2 Voice Training
- **Goal:** Personalize voice recognition for better accuracy
- **Implementation:** Collect voice samples and train models

#### 4.3 Scheduling & Reminders
- **Goal:** "Set a reminder for 3 PM" or "Schedule meeting"
- **Implementation:** Integration with calendar APIs

#### 4.4 Smart Home Integration
- **Goal:** Control IoT devices via voice
- **Implementation:** MQTT or Home Assistant integration

```python
# Example: Control smart lights
def control_lights(action):
    if action == "on":
        mqtt_client.publish("home/lights/bedroom", "on")
    elif action == "off":
        mqtt_client.publish("home/lights/bedroom", "off")
```

#### 4.5 Machine Learning
- **Goal:** Learn user preferences and improve over time
- **Implementation:** Use scikit-learn for user behavior prediction

#### 4.6 Cross-Platform Support
- **Goal:** Support macOS, Linux, and Windows
- **Implementation:** Use cross-platform libraries

```python
import platform

def get_app_path(app_name):
    if platform.system() == "Darwin":  # macOS
        return f"/Applications/{app_name}.app"
    elif platform.system() == "Linux":
        return f"/usr/bin/{app_name}"
    else:  # Windows
        return find_windows_app(app_name)
```

### Phase 5: Integration (Advanced)

#### 5.1 Calendar Integration
- Google Calendar, Outlook calendar events
- Display schedule, add events by voice

#### 5.2 Email Integration
- Check emails, read emails aloud
- Send emails by voice dictation

#### 5.3 Weather & News
- Current weather and forecasts
- News headlines and briefings

#### 5.4 Music Control
- Play/pause/next/previous for music players
- Queue management

#### 5.5 Task Management
- Integration with TODO apps
- Task creation and tracking

### Implementation Roadmap

```
Q3 2026: Phase 1 (Core Improvements)
├─ Wake word detection
├─ Graceful shutdown handling
└─ Command history & logging

Q4 2026: Phase 2 (Intelligence)
├─ NLP integration
├─ AI-powered responses
└─ Context awareness

Q1 2027: Phase 3 (Extensibility)
├─ Plugin system
├─ Configuration files
└─ Custom commands

Q2 2027: Phase 4 (Advanced Features)
├─ Multi-language support
├─ Voice training
├─ Smart home integration
└─ ML-based learning

Q3 2027: Phase 5 (Integration)
├─ Calendar & email
├─ Weather & news
├─ Music control
└─ Task management
```

---

## Troubleshooting

### Common Issues

**Issue: "Listening timed out"**
- **Cause:** No audio input detected within 5 seconds
- **Solution:** Speak louder or closer to microphone
- **Check:** Verify microphone is working: Settings → Sound

**Issue: "Could not understand audio"**
- **Cause:** Poor audio quality or unclear speech
- **Solution:** Reduce background noise, speak clearly
- **Check:** Test microphone in Sound Settings

**Issue: "Could not request results from Google Speech Recognition service"**
- **Cause:** No internet connection
- **Solution:** Check internet connectivity
- **Check:** Run `ping google.com` in terminal

**Issue: ImportError for modules**
- **Cause:** Missing `__init__.py` files
- **Solution:** Ensure all subdirectories have `__init__.py`
- **Check:** Run `python validate_application.py`

**Issue: "Chrome not found on this system"**
- **Cause:** Chrome not installed in standard location
- **Solution:** Install Chrome or modify path in `commands/apps.py`
- **Check:** Run `where chrome` in PowerShell

**Issue: Text-to-speech not working**
- **Cause:** No audio output devices
- **Solution:** Check speaker configuration in Sound Settings
- **Check:** Test with another application

### Debugging Tips

1. **Run validation suite:** `python validate_application.py`
2. **Check imports:** `python -c "import speech_recognition; import pyttsx3"`
3. **Test microphone:** Use Windows Sound Settings
4. **Test speakers:** Use volume mixer
5. **Check internet:** `ping google.com`
6. **View logs:** Look for error messages in console output
7. **Enable verbose output:** Add print statements in modules

---

## Contributing

### Guidelines

1. **Test before submitting:** Run `python validate_application.py`
2. **Follow PEP 8:** Use consistent code style
3. **Document changes:** Add comments for complex logic
4. **Update tests:** Add tests for new features
5. **Create issues:** Report bugs with detailed information

### Development Setup

```bash
# Clone repository
git clone <repository-url>
cd "AI Assistant in Python"

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
python validate_application.py
```

---

## License

This project is provided as-is for educational and personal use.

---

## Contact & Support

For issues, questions, or suggestions:
1. Check the Troubleshooting section
2. Review VALIDATION_REPORT.md for detailed diagnostics
3. Run `python validate_application.py` to verify system status

---

## Acknowledgments

**Built with:**
- Python 3.14.2
- SpeechRecognition library (for Google Speech-to-Text)
- pyttsx3 (for Text-to-Speech)
- Windows speech and audio APIs

**Inspiration:**
- Virtual assistants (Cortana, Alexa, Siri)
- Voice interface possibilities
- Desktop automation needs

---

**Status:** ✓ Fully Functional and Production Ready

Last Updated: May 21, 2026
