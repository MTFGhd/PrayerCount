# Smart Rakah Counter

## Goal
This project is a simple proof-of-concept that counts the number of rak'ahs (units of Islamic prayer) by listening for the phrase "سمع الله لمن حمده" which is recited aloud by the worshipper after rising from the bowing (ruku'). Each detection of that phrase increments the prayer counter.

---

## Algorithm / How it works

1. Audio input
- The app listens through the system microphone.
- `pause_threshold` is set to 0.8 seconds and `phrase_threshold` to 0.6 to adjust sensitivity.

2. Speech-to-text
- Captured audio is sent to Google Speech Recognition (via `speech_recognition`).
- The recognition is configured for Arabic (`language="ar"`).

3. Phrase detection
- The recognized text is searched for the exact phrase "سمع الله لمن حمده".
- If found, the counter is incremented by 1.

4. Counter logic
- `counter` starts at 0.
- Each detection: `counter += 1`.
- When `counter == 4`, the program exits (proof-of-concept stops at 4).

5. Visual feedback
- The project prints simple ASCII art frames (stored in `numbers`) to show progress after each detection.

---

## Files / Components

- `Listner.py` — contains the `Listner()` function that records from the microphone and calls Google recognizer. It returns the recognized text or raises an exception on failure.
- `POC.py` — the main loop: calls `Listner()`, looks for the phrase, increments the counter, prints the ASCII art from `numbers`, and exits when the counter reaches 4.

---

## Example runtime flow

- Start the program.
- Perform a rak'ah and say: "سمع الله لمن حمده" after rising from bowing.
- Program detects phrase → `counter = 1` → prints frame for stage 1.
- Repeat until `counter` reaches 4 → program exits.

---

## Technologies
- `speech_recognition` — Python library for speech recognition.
- Google Speech Recognition (online) — used via `speech_recognition`'s `recognize_google`.
- `pyaudio` (or alternative) — microphone access.
- `rich` — optional terminal coloring for printed ASCII art.

---

## Requirements
```
speech_recognition
pyaudio (or sounddevice backend)
google-cloud-speech (if switching to cloud client)
rich
```

Note: The current code uses `recognize_google` from `speech_recognition` which performs online recognition and requires internet access.

---

## Religious/context notes
- The phrase "سمع الله لمن حمده" is said when standing up after bowing (ruku').
- The project counts occurrences of that phrase as a proxy for completed rak'ahs.
- The app is a technical aid and not a replacement for religious practice or intention.

---

## Strengths
- Simple, focused proof-of-concept for speech-triggered counters.
- Arabic language recognition supported by configuration.
- Visual ASCII feedback for clarity in terminal.

## Limitations / Challenges
- Accuracy depends on microphone quality and background noise.
- Precise phrase matching is brittle (variants or pronunciation differences may not match).
- Uses online recognition (internet and privacy implications).
- Program currently stops at 4; needs to be extended for variable-length prayers.

---

## Privacy & Security
- Audio is sent to Google's recognition service when using `recognize_google`.
- Protect any API keys if you migrate to a cloud client.

---

## Version
- 1.0 — Proof of Concept (March 2026)

---

## Developer notes
- To improve reliability consider:
  - Adding fuzzy matching or normalization of recognized text.
  - Using local/offline speech models (e.g., VOSK) to avoid sending audio off-device.
  - Supporting different phrase variants or configurable phrases per user.

---

File created: README_en.md
