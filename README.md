# Python Projects

A collection of beginner-friendly Python projects built to practise Python fundamentals, OOP, libraries, and real-world programming concepts.

Each project is a standalone Python program.

## Projects

### 1. Simple Calculator

- Addition, subtraction, multiplication, and division.
- Supports multiple values.
- Handles division-by-zero errors.

### 2. ATM Simulator

- Set and change PIN.
- Deposit and withdraw cash.
- Check account balance.
- View transaction history.
- PIN authentication using hashing.

### 3. Cipher Guess

- Random number guessing game.
- Higher-or-lower hints.
- Input validation and limited attempts.
- Tracks game statistics.
- Replay or quit.

### 4. Web Assistant

- Open popular websites and custom URLs.
- Validate URLs and check server responses.
- Search Google.
- Open songs from a predefined list.

### 5. Voice Assistant

- Recognise voice commands.
- Respond using text-to-speech.
- Open websites and songs.
- Announce date and time.
- Answer general questions using Google Gemini.

## Technologies Used

| Project           | Libraries and Modules                                                                  |
| ----------------- | -------------------------------------------------------------------------------------- |
| Simple Calculator | None                                                                                   |
| ATM Simulator     | `hashlib`, `time`                                                                      |
| Cipher Guess      | `random`                                                                               |
| Web Assistant     | `webbrowser`, `urllib.parse`, `requests`                                               |
| Voice Assistant   | `speech_recognition`, `edge-tts`, `pygame`, `webbrowser`, `time`, `google-genai`, `os` |

## Python Concepts Practised

- Variables, data types, and loops
- Functions, classes, and objects
- Lists, dictionaries, and `*args`
- Input validation and exception handling
- OOP and encapsulation
- Hashing, URL handling, and API integration
- Speech recognition and text-to-speech

## Requirements

- Python 3
- pip
- Internet connection for online features

Install the required packages for each project using `pip`.

**Voice Assistant:** Requires a microphone, audio support, and a Gemini API key stored in the `GEMINI_API_KEY` environment variable.

## How to Run

Open a terminal in the repository directory and run:

```bash
python atm_simulator.py
```

Replace the filename with the project you want to run.

## Repository Structure

```text
Python-Projects/
├── README.md
├── simple_calculator.py
├── cipher_guess.py
├── web_assistant.py
├── voice_assistant.py
└── atm_simulator.py
```

## Note

These projects are created for learning and practice, not production use.

## Author

Created as part of my Python learning journey.

GitHub: https://github.com/chandudesoju
