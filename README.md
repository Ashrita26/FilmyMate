# 🎬 FilmyMate – Your Personal AI Movie Companion

An AI-powered cinematic companion designed to make conversations more fun, personal, and entertaining! FilmyMate lets users interact with an AI companion whose personality, language, and companion preferences can be customized.

🌐 **Live Demo:** https://filmymate-ashrita.streamlit.app/

📂 **GitHub Repository:** https://github.com/Ashrita26/FilmyMate

---

## ✨ Features

- 💬 **AI-Powered Conversations:** Chat with an AI companion using Google's Gemini API.
- 🎭 **Customizable Personality:** Choose from different personalities:
  - Funny & Sarcastic
  - Lovey-Dovey & Flirty
  - Caring & Supportive
  - Filmy & Dramatic
- 👥 **Companion Selection:** Choose your preferred companion.
- 🌍 **Multilingual Conversations:** Select from multiple language options, including English, Telugu, Hindi, Tamil, Malayalam, and Kannada.
- ⚙️ **Personalized Settings:** Customize your companion experience.
- 🎨 **Cinematic UI:** Enjoy a dark purple and pink-themed interface with movie-inspired visuals and animations.
- ☁️ **Cloud Deployment:** Access FilmyMate online without installing the application locally.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and web application framework |
| Google Gemini API | AI-powered conversation generation |
| JSON | Data handling and API communication |
| HTML & CSS | UI styling and visual customization |
| Git & GitHub | Version control and source code management |
| Streamlit Community Cloud | Application deployment |

---

## 📁 Project Structure

```text
FilmyMate/
│
├── app.py
├── requirements.txt
├── test_app.py
│
├── agent/
│   ├── companion.py
│   ├── memory.py
│   └── personality.py
│
├── prompts/
│   └── companion_prompt.txt
│
├── assets/
│
├── data/
│
└── .streamlit/
    └── secrets.toml
```

---

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Ashrita26/FilmyMate.git
```

### 2. Navigate to the project directory

```bash
cd FilmyMate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a file named `secrets.toml` inside the `.streamlit` folder.

Add your API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never upload your API key or `secrets.toml` file to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal to access FilmyMate.

---

## ☁️ Deployment

FilmyMate is deployed using **Streamlit Community Cloud**.

You can access the live application here:

👉 https://filmymate-ashrita.streamlit.app/

The Gemini API key is configured through Streamlit Cloud's private secrets settings.

---

## 🎯 Project Objective

The objective of FilmyMate is to create an interactive AI companion that offers personalized conversations through customizable personalities and multilingual support.

Instead of providing a generic chatbot experience, FilmyMate focuses on making AI conversations more engaging, expressive, and entertaining.

---

## 👩‍💻 Developer

**Ashrita Davaleswarapu**

B.Tech – Computer Science and Engineering

- GitHub: [@Ashrita26](https://github.com/Ashrita26)
- Project: [FilmyMate](https://github.com/Ashrita26/FilmyMate)
- Live Application: [Try FilmyMate](https://filmymate-ashrita.streamlit.app/)

---

⭐ If you like FilmyMate, consider giving this repository a star!

**Made with ❤️, Python, and AI.**
