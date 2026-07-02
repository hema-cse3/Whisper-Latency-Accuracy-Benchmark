# 🎙 Whisper AI Latency vs Accuracy Benchmark


## 📌 Project Overview

This project is a **speech-to-text benchmarking system** using OpenAI Whisper AI models.

The main goal is to compare different Whisper models based on:

- ⏱ Processing Speed (Latency)
- 📊 Transcription Accuracy (WER - Word Error Rate)


The same audio file is tested using three Whisper models:

- Whisper Tiny
- Whisper Base
- Whisper Small


---

# ⚙️ How The Project Works


User uploads an audio file

⬇️

Audio is processed by Whisper Models

⬇️

Speech is converted into text

⬇️

Processing time and accuracy are calculated

⬇️

Comparison results are displayed


---

# 🛠 Technologies Used

- Python
- Flask
- OpenAI Whisper
- Jiwer
- HTML
- CSS


---

# ✨ Features

✅ Upload audio files  
✅ Convert speech into text  
✅ Compare multiple Whisper models  
✅ Measure processing time  
✅ Calculate WER accuracy  
✅ Display benchmark results  


---

# 📂 Project Structure

|
├── app.py
│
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

# 📊 Benchmark Output


The system compares each model based on:

| Model | Generated Text | Processing Time | WER |
|------|----------------|-----------------|-----|
| Whisper Tiny | Speech converted text | Faster | Accuracy Score |
| Whisper Base | Speech converted text | Medium | Accuracy Score |
| Whisper Small | Speech converted text | Slower | Accuracy Score |


### Example Result:


| Model | Generated Text | Processing Time | WER |
|---|---|---|---|
| Tiny | Hello, I'm learning artificial intelligence | 1.17 sec | 0.6 |
| Base | Hello, I am learning artificial intelligence | 1.6 sec | 1.0 |
| Small | Hello, I am learning artificial intelligence | 5.28 sec | 1.0 |


---

# 🖥️ Application Screenshots


## Upload Interface

![alt text](<Screenshot 2026-06-29 161705.png>)

## Benchmark Result Page

![alt text](<Screenshot 2026-06-29 161823.png>)

---

# 💡 Benchmark Conclusion


### Whisper Tiny

- Fastest model
- Requires less processing time
- Accuracy can be lower


### Whisper Base

- Balanced performance
- Good speed and accuracy


### Whisper Small

- Better understanding of speech
- Higher processing time


## Recommendation

For real-time applications:
➡️ Choose Tiny/Base


For applications where accuracy is more important:
➡️ Choose Small


---

# 🎯 Learning Outcome


Through this project, I learned:

- How speech-to-text AI models work
- How to compare AI model performance
- Measuring latency and accuracy
- Flask web application development
- AI model integration
