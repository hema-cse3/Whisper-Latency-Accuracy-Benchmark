# Whisper AI Latency vs Accuracy Benchmark

## Project Overview

This project is a speech-to-text benchmarking system using OpenAI Whisper models.

The system compares three Whisper models:
- Whisper Tiny
- Whisper Base
- Whisper Small

The same audio file is processed through all models and their performance is compared based on:

- Processing Time (Latency)
- Accuracy (Word Error Rate)

---

## How It Works

1. User uploads an audio file.
2. The audio is processed using different Whisper models.
3. Each model generates a transcript.
4. Processing time and WER are calculated.
5. Results are displayed on a web interface.

---

## Technologies Used

- Python
- Flask
- OpenAI Whisper
- Jiwer
- HTML
- CSS

---

## Features

- Audio upload
- Speech-to-text conversion
- Whisper model comparison
- Latency measurement
- WER accuracy evaluation

---

## Installation

Install required libraries:
