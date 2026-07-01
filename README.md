# Whisper AI Latency vs Accuracy Benchmark

## Project Overview

This project is a speech-to-text benchmarking system using OpenAI Whisper AI models.

The main purpose is to compare different Whisper models based on:
- Speed (Latency)
- Accuracy (WER - Word Error Rate)

The same audio file is tested using:
- Whisper Tiny
- Whisper Base
- Whisper Small

---

## How It Works

User uploads an audio file.

Audio File
⬇️

Whisper Models  
(Tiny / Base / Small)

⬇️

Speech converted into Text

⬇️

Performance Comparison

⬇️

Results Displayed

---

## Features

- Upload audio files
- Convert speech into text
- Compare multiple Whisper models
- Measure processing time
- Calculate transcription accuracy using WER
- Display benchmark results in web interface

---

## Technologies Used

- Python
- Flask
- OpenAI Whisper
- Jiwer
- HTML
- CSS

---

## Project Structure
Whisper-Latency-Accuracy-Benchmark

│
├── app.py
├── requirements.txt
│
├── templates
│ └── index.html
│
├── static
│ └── style.css
│
└── README.md

---

## Output

The system displays:

| Model | Generated Text | Processing Time | WER |
|------|----------------|----------------|-----|
| Tiny | Whisper Output | Seconds | Score |
| Base | Whisper Output | Seconds | Score |
| Small | Whisper Output | Seconds | Score |

---

## Screenshots

### Upload Page
 
 ![alt text](<Screenshot 2026-06-29 161705.png>)


### Benchmark Results
![alt text](<Screenshot 2026-06-29 161823.png>)

---

## Conclusion

This project helps understand the balance between speed and accuracy in speech recognition models.

Whisper Tiny provides faster results, while larger models like Small provide better accuracy.

The benchmark helps choose a suitable model based on application requirements.
