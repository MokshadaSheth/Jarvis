# 🎙️ Voice Assistant in Python (Jarvis)

A beginner-friendly **Python Voice Assistant** that listens to voice commands and performs useful tasks such as opening applications, switching tabs, searching the web, and responding with speech.

This project is built step-by-step to help learners understand **speech recognition, text-to-speech, system automation, and basic OS control**.

---

## 🚀 Features

* 🎤 Speech-to-text using microphone
* 🔊 Text-to-speech responses
* 🔁 Continuous listening loop
* 🕒 Tell current **time** and **date**
* 🌐 Search the web using voice
* 🖥️ Open applications (Word, Chrome, Notepad, etc.)
* ⌨️ Keyboard control using voice:

  * Switch applications (Alt + Tab)
  * Change browser tabs (Ctrl + Tab)
* 🛑 Exit assistant using voice command

---

## 🛠️ Technologies & Libraries Used

* **Python 3.8+**
* `speech_recognition` – Voice input
* `pyttsx3` – Text to speech
* `pyaudio` – Microphone access
* `pyautogui` – Keyboard automation
* `webbrowser` – Web search
* `datetime` – Time & date
* `os` – System commands

---

## 📂 Project Structure

```
Voice_Assistant/
│
├── assistant.py
├── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone / Download Project

```bash
git clone <your-repo-link>
cd Voice_Assistant
```

### 2️⃣ Install Required Libraries

```bash
pip install speechrecognition pyttsx3 pyaudio pyautogui
```

⚠️ **Note (Windows Users):**
If `pyaudio` installation fails, install the appropriate wheel file.

---

## ▶️ How to Run

```bash
python assistant.py
```

Make sure:

* Microphone is connected and working
* Volume is not muted

---

## 🗣️ Supported Voice Commands

| Command                   | Action                       |
| ------------------------- | ---------------------------- |
| `hello`                   | Greeting                     |
| `how are you`             | Status response              |
| `what is the time`        | Current time                 |
| `what is the date`        | Current date                 |
| `search python tutorials` | Google search                |
| `open word`               | Open MS Word                 |
| `open chrome`             | Open Chrome                  |
| `open notepad`            | Open Notepad                 |
| `change app`              | Switch application (Alt+Tab) |
| `change tab`              | Switch browser tab           |
| `stop / exit`             | Exit assistant               |

---

## ⌨️ Keyboard Automation

This project uses **pyautogui** to simulate real keyboard actions.

Examples:

* `Alt + Tab` → Switch apps
* `Ctrl + Tab` → Change browser tab

⚠️ **Safety Tip:** Move mouse to top-left corner to stop pyautogui.

---

## 🧠 Learning Outcomes

* Hands-on experience with Python automation
* Understanding OS-level interactions
* Voice-based human-computer interaction
* Debugging real-world library issues

---

## 🔮 Future Enhancements

* Wake word ("Hey Jarvis")
* Close apps by voice
* Control volume / brightness
* AI-powered responses (ChatGPT API)
* GUI using Tkinter

---

## 👩‍💻 Author

**Mokshada Sheth**
B.E. Computer Engineering | Flutter | Python | AI Enthusiast

---

## ⭐ Acknowledgements

* Google Speech Recognition
* Python Open Source Community

---
