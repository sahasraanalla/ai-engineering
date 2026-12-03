# AI Engineering

A collection of small, standalone Python projects exploring LLM APIs, prompt engineering, RAG systems, and AI agents.

## Projects

### 1. CLI Gemini Chatbot (`cli-gemini-chatbot/`)
A multi-turn terminal chatbot built with the `google-genai` SDK.
- **`hello_gemini.py`** — Basic single-prompt API request.
- **`chatbot.py`** — Interactive command-line chat session with conversation history, empty-input handling, and error catching.

## Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/sahasraanalla/ai-engineering](https://github.com/sahasraanalla/ai-engineering)
   cd ai-engineering
2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install google-genai python-dotenv
   ```

4. **Configure your API key:**
   Create a `.env` file in the root folder and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

5. **Run the scripts:**
   ```bash
   python cli-gemini-chatbot/hello_gemini.py
   python cli-gemini-chatbot/chatbot.py
   ```