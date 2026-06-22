# 🧠 SmartDoc Analyzer

> **AI-powered multimodal document analyzer** — Upload any PDF, DOCX, or Image and instantly chat with it, generate quizzes, search words, and get summaries. Built with Streamlit + Google Gemini (Free API).

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-red?style=flat-square&logo=streamlit)
![Gemini](https://img.shields.io/badge/Gemini-1.5%20Flash-orange?style=flat-square&logo=google)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 💬 **Q&A Chat** | Ask any question → get precise answers extracted from the document |
| ❓ **Quiz Generator** | Auto-generate MCQ, Short Answer, True/False, or Mixed questions |
| 🔍 **Word Search** | Check if any word/phrase exists — with count + context snippets |
| 📋 **Bulk Word Checker** | Check multiple words at once and download results |
| 📝 **AI Summarizer** | Structured summary with key points, main topic, and takeaway |
| 🎯 **Info Extractor** | Extract dates, names, numbers, action items, definitions |
| 📖 **Raw Text View** | See and download extracted text from any document |

## 📁 Supported File Types

- **PDF** — Any PDF document (text-based)
- **DOCX** — Microsoft Word files
- **Images** — PNG, JPG, JPEG, WEBP (uses Gemini Vision for OCR)

---

## 🚀 Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/rizz01107/smartdoc-analyzer.git
cd smartdoc-analyzer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get your FREE Gemini API Key
1. Go to **[aistudio.google.com](https://aistudio.google.com)**
2. Click **"Get API Key"** → Create key
3. Copy the key (starts with `AIza...`)
> ✅ No credit card required — Gemini 1.5 Flash is free!

### 4. Run the app
```bash
streamlit run app.py
```

### 5. Use the app
1. Paste your API key in the sidebar
2. Upload a PDF, DOCX, or image
3. Switch between tabs to analyze!

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | Streamlit (custom CSS dark theme) |
| **AI Model** | Google Gemini 1.5 Flash (Free) |
| **PDF Reading** | PyMuPDF (fitz) |
| **DOCX Reading** | python-docx |
| **Image OCR** | Gemini Vision API |
| **Image Processing** | Pillow |

---

## 📂 Project Structure

```
SmartDocAnalyzer/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── .gitignore          # Git ignore rules
```

---

## 💡 Usage Examples

### Q&A Chat
```
You: What are the main conclusions of this research?
Bot: The paper concludes that transformer-based models achieve 
     92.3% accuracy on benchmark tasks, outperforming CNN baselines...
```

### Word Search
```
Search: "neural network"
Result: ✅ Found 14 times
Context: "...deep neural network architecture used for..."
```

### Quiz Generation
```
Type: MCQ | Count: 5
Q1. What is the primary objective of the study?
    A) To reduce cost  B) To improve accuracy ✓
    C) To collect data  D) To train models
```

---

## 🔑 Save Your API Key (Skip Typing Every Time)

The app auto-loads your key from 3 places — pick one:

### Option 1 — `.env` file (Local use)
```bash
# Rename .env.example to .env
cp .env.example .env
# Edit .env and add your key
GEMINI_API_KEY=AIzaYourKeyHere
```

### Option 2 — `secrets.toml` (Streamlit Cloud deployment)
```bash
# Rename the example file
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# Edit and add your key
GEMINI_API_KEY = "AIzaYourKeyHere"
```

### Option 3 — System environment variable
```bash
export GEMINI_API_KEY=AIzaYourKeyHere  # Linux/Mac
set GEMINI_API_KEY=AIzaYourKeyHere     # Windows
```

> ⚠️ Never commit `.env` or `secrets.toml` to GitHub — both are already in `.gitignore`!

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📄 License

MIT License — feel free to use, modify, and distribute.

---

## 👨‍💻 Author

**Muhammad Rizwan (Rizz)**  
[![GitHub](https://img.shields.io/badge/GitHub-rizz01107-black?style=flat-square&logo=github)](https://github.com/rizz01107)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-rizz01107-blue?style=flat-square&logo=linkedin)](https://linkedin.com/in/rizz01107)

> *BS Artificial Intelligence | AI/ML Engineer | Building cool stuff*

---

⭐ **Star this repo if it helped you!**