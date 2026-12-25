# 🔥 Brutal AI Website UI/UX Roaster

An AI-powered web application that captures a live screenshot of any website and uses Google's Gemini Multimodal Vision model to deliver a brutally honest UI/UX critique, score, and actionable design fixes.

## ✨ Features
- **Live Website Capture:** Automatically fetches full-page screenshots via the Microlink API.
- **Multimodal AI Vision:** Uses `gemini-3.5-flash-lite` to analyze visual layout, typography, clutter, and color contrast.
- **Actionable Feedback:** Provides a 1–10 design score, savage roast points, and 3 concrete improvements.

## 🛠️ Tech Stack
- **Frontend & UI:** Python, Streamlit
- **AI Engine:** Google Gen AI SDK (`gemini-3.5-flash-lite`)
- **Screenshot Engine:** Microlink REST API

## 🚀 Run Locally
1. Clone this repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`
