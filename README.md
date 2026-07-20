# ⚡ CodeCraft AI

**CodeCraft AI** is a full-stack web application that turns plain-English
prompts into clean, executable code using the OpenAI API. Type what you want
to build — e.g. *"Create a Python calculator"* — and CodeCraft AI generates
ready-to-use code in a sleek, dark-themed code editor.

---

## ✨ Features

- 🎨 Modern, responsive, dark-themed UI with gradient accents
- 📝 Large prompt input box for describing what you want to build
- 🤖 AI-powered code generation via the OpenAI API
- 🖥️ Syntax-style output panel that displays only clean, executable code
- ⏳ Loading spinner while the AI is generating a response
- 📋 One-click **Copy Code** button
- 🗑️ **Clear** button to reset the workspace
- 🛡️ Robust backend error handling with clear JSON error messages
- 📱 Fully responsive — works great on desktop, tablet, and mobile

---

## 🧱 Tech Stack

| Layer      | Technology                     |
|------------|---------------------------------|
| Backend    | Python 3.14, Flask 3.x           |
| Frontend   | HTML5, CSS3, Vanilla JavaScript |
| AI Engine  | OpenAI API (latest SDK)         |
| Config     | python-dotenv (.env)             |

---

## 📁 Folder Structure

```
CodeCraft-AI/
│
├── app.py                # Flask backend & REST API
├── requirements.txt       # Python dependencies
├── .env.example           # Example environment variables
├── README.md              # Project documentation (this file)
│
├── templates/
│   └── index.html         # Main HTML page
│
├── static/
│   ├── style.css          # Dark theme, modern UI styling
│   └── script.js          # Frontend logic (fetch, copy, clear, spinner)
│
└── downloads/              # Reserved for future downloadable code exports
```

---

## 🚀 Installation

### 1. Clone or download the project

```bash
git clone https://github.com/your-username/CodeCraft-AI.git
cd CodeCraft-AI
```

### 2. Create a virtual environment (recommended)

```bash
python3.14 -m venv venv

# Activate it:
# macOS / Linux
source venv/bin/activate
# Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 API Key Configuration

CodeCraft AI uses environment variables to keep your API key secure.

1. Copy the example file:

   ```bash
   cp .env.example .env
   ```

2. Open `.env` and add your OpenAI API key:

   ```env
   OPENAI_API_KEY=sk-your-real-api-key-here
   OPENAI_MODEL=gpt-4o-mini
   FLASK_DEBUG=True
   FLASK_PORT=5000
   ```

   > 🔒 **Never commit your real `.env` file to version control.**
   > Only `.env.example` (with placeholder values) should be committed.

You can get an API key from the [OpenAI Platform](https://platform.openai.com/api-keys).

---

## ▶️ Running the Project

Start the Flask development server:

```bash
python app.py
```

By default the app runs at:

```
http://127.0.0.1:5000
```

Open that URL in your browser, type a prompt like:

> "Create a Python calculator"

...and click **Generate Code** 🚀

---

## 🔌 API Reference

### `POST /generate`

Generates code from a natural-language prompt.

**Request body:**

```json
{
  "prompt": "Create a Python calculator"
}
```

**Successful response (200):**

```json
{
  "success": true,
  "code": "def add(a, b):\n    return a + b\n..."
}
```

**Error response (400 / 500):**

```json
{
  "success": false,
  "error": "Prompt cannot be empty."
}
```

---

## 🧩 Code Quality

- Modular functions with single responsibilities
- Descriptive naming conventions throughout
- Inline comments explaining each major step
- Centralized error handling with safe JSON error responses
- Frontend/backend cleanly separated (templates / static / app.py)
