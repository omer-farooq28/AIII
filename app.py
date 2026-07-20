import os
import traceback

from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from openai import OpenAI

# ---------------------------------------------------------------------------
# 1. Load environment variables from .env file
# ---------------------------------------------------------------------------
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
FLASK_DEBUG = os.getenv("FLASK_DEBUG", "True").lower() == "true"
FLASK_PORT = int(os.getenv("FLASK_PORT", "5000"))

# ---------------------------------------------------------------------------
# 2. Initialize Flask app
# ---------------------------------------------------------------------------
app = Flask(__name__)

# ---------------------------------------------------------------------------
# 3. Initialize OpenAI client (only if API key is present)
# ---------------------------------------------------------------------------
client = None
if OPENAI_API_KEY:
    client = OpenAI(api_key=OPENAI_API_KEY)


# ---------------------------------------------------------------------------
# 4. Helper function: build the system prompt
# ---------------------------------------------------------------------------
def build_system_prompt():
    """
    Returns the system-level instruction that forces the AI model
    to output ONLY clean, executable code with no extra explanation,
    no markdown fences, and no conversational text.
    """
    return (
        "You are CodeCraft AI, an expert senior software engineer. "
        "Your ONLY job is to generate clean, correct, production-ready, "
        "and fully executable code based on the user's request. "
        "Rules you must always follow:\n"
        "1. Return ONLY the code. No explanations, no greetings, no summaries.\n"
        "2. Do NOT wrap the code in markdown triple backticks.\n"
        "3. Add short inline comments inside the code only where helpful.\n"
        "4. If the user does not specify a language, default to Python.\n"
        "5. The code must be complete and ready to run/copy-paste as-is."
    )


def clean_code_output(raw_text: str) -> str:
    """
    Cleans the raw text returned by the model.
    Some models still wrap output in ``` fences even when told not to,
    so this function strips those fences if present.
    """
    text = raw_text.strip()

    if text.startswith("```"):
        lines = text.split("\n")
        # Remove first line (``` or ```python)
        if lines[0].startswith("```"):
            lines = lines[1:]
        # Remove last line if it's a closing fence
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        text = "\n".join(lines)

    return text.strip()


# ---------------------------------------------------------------------------
# 5. Routes
# ---------------------------------------------------------------------------
@app.route("/")
def home():
    """Renders the main homepage (index.html)."""
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate_code():
    """
    POST /generate
    ---------------
    Expected JSON body:
        { "prompt": "Create a Python calculator" }

    Returns JSON:
        Success -> { "success": true, "code": "<generated code>" }
        Failure -> { "success": false, "error": "<error message>" }
    """
    try:
        # ---- 5.1 Validate incoming request ----
        data = request.get_json(silent=True)

        if not data or "prompt" not in data:
            return jsonify({
                "success": False,
                "error": "Missing 'prompt' field in request body."
            }), 400

        user_prompt = data.get("prompt", "").strip()

        if not user_prompt:
            return jsonify({
                "success": False,
                "error": "Prompt cannot be empty."
            }), 400

        if len(user_prompt) > 2000:
            return jsonify({
                "success": False,
                "error": "Prompt is too long. Please limit to 2000 characters."
            }), 400

        # ---- 5.2 Check that OpenAI client is configured ----
        if client is None:
            return jsonify({
                "success": False,
                "error": (
                    "OpenAI API key not configured. "
                    "Please set OPENAI_API_KEY in your .env file."
                )
            }), 500

        # ---- 5.3 Call the OpenAI API ----
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": build_system_prompt()},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.3,
            max_tokens=1500,
        )

        raw_output = response.choices[0].message.content
        generated_code = clean_code_output(raw_output)

        # ---- 5.4 Return the generated code ----
        return jsonify({
            "success": True,
            "code": generated_code
        }), 200

    except Exception as exc:
        # Log full traceback to console for debugging, but return a
        # safe, generic error message to the client.
        print("[ERROR] /generate failed:")
        traceback.print_exc()

        return jsonify({
            "success": False,
            "error": f"Something went wrong while generating code: {str(exc)}"
        }), 500


@app.errorhandler(404)
def not_found(_error):
    """Custom 404 handler returning JSON instead of HTML."""
    return jsonify({"success": False, "error": "Route not found."}), 404


@app.errorhandler(500)
def server_error(_error):
    """Custom 500 handler returning JSON instead of HTML."""
    return jsonify({"success": False, "error": "Internal server error."}), 500


# ---------------------------------------------------------------------------
# 6. Run the app
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=FLASK_DEBUG, port=FLASK_PORT)
