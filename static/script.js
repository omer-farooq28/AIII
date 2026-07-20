/**
 * CodeCraft AI - Frontend Logic
 * ==============================
 * Handles:
 *  - Sending the user's prompt to the Flask backend (/generate)
 *  - Displaying the generated code
 *  - Loading spinner while waiting for a response
 *  - Copy-to-clipboard button
 *  - Clear button
 */

// ---- DOM element references ----
const promptInput = document.getElementById("promptInput");
const generateBtn = document.getElementById("generateBtn");
const clearBtn = document.getElementById("clearBtn");
const copyBtn = document.getElementById("copyBtn");
const btnText = document.getElementById("btnText");
const btnSpinner = document.getElementById("btnSpinner");
const codeContent = document.getElementById("codeContent");
const errorMessage = document.getElementById("errorMessage");

const DEFAULT_CODE_PLACEHOLDER = "// Your generated code will appear here...";

/**
 * Toggles the loading state of the Generate button.
 * @param {boolean} isLoading
 */
function setLoadingState(isLoading) {
    generateBtn.disabled = isLoading;
    clearBtn.disabled = isLoading;

    if (isLoading) {
        btnText.textContent = "Generating...";
        btnSpinner.classList.remove("hidden");
    } else {
        btnText.textContent = "✨ Generate Code";
        btnSpinner.classList.add("hidden");
    }
}

/**
 * Displays an error message below the prompt box.
 * @param {string} message
 */
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove("hidden");
}

/** Hides the error message box. */
function hideError() {
    errorMessage.textContent = "";
    errorMessage.classList.add("hidden");
}

/**
 * Sends the prompt to the Flask backend and renders the response.
 */
async function generateCode() {
    const prompt = promptInput.value.trim();

    hideError();

    if (!prompt) {
        showError("Please enter a prompt before generating code.");
        return;
    }

    setLoadingState(true);

    try {
        const response = await fetch("/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ prompt }),
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Failed to generate code. Please try again.");
        }

        codeContent.textContent = data.code;
    } catch (err) {
        showError(err.message || "Something went wrong. Please try again.");
    } finally {
        setLoadingState(false);
    }
}

/** Clears both the prompt input and the output code area. */
function clearAll() {
    promptInput.value = "";
    codeContent.textContent = DEFAULT_CODE_PLACEHOLDER;
    hideError();
    promptInput.focus();
}

/** Copies the generated code to the clipboard. */
async function copyCode() {
    const code = codeContent.textContent;

    if (!code || code === DEFAULT_CODE_PLACEHOLDER) {
        return;
    }

    try {
        await navigator.clipboard.writeText(code);

        const originalText = copyBtn.textContent;
        copyBtn.textContent = "✅ Copied!";
        copyBtn.classList.add("copied");

        setTimeout(() => {
            copyBtn.textContent = originalText;
            copyBtn.classList.remove("copied");
        }, 1800);
    } catch (err) {
        showError("Failed to copy code to clipboard.");
    }
}

// ---- Event listeners ----
generateBtn.addEventListener("click", generateCode);
clearBtn.addEventListener("click", clearAll);
copyBtn.addEventListener("click", copyCode);

// Allow Ctrl+Enter / Cmd+Enter to trigger generation from the textarea
promptInput.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
        e.preventDefault();
        generateCode();
    }
});
