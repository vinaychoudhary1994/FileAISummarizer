import os
import sys
from google import genai

# ==============================================================================
# CONFIGURATION
# Replace 'YOUR_GEMINI_API_KEY' with your actual Gemini API key from Google AI Studio.
# You can also set the GEMINI_API_KEY environment variable.
# ==============================================================================
API_KEY = "YOUR_GEMINI_API_KEY"


def get_api_key() -> str:
    """Returns the hardcoded API key or retrieves it from environment variables."""
    key = API_KEY if API_KEY != "YOUR_GEMINI_API_KEY" else os.environ.get("GEMINI_API_KEY", API_KEY)
    return key


def summarize_file(file_path: str, model_name: str = "gemini-3.6-flash") -> str:
    """
    Reads a text file and generates a detailed summary using the Gemini API.

    :param file_path: Path to the text document to summarize.
    :param model_name: Gemini model to use (default: 'gemini-3.6-flash').
    :return: Generated summary text.
    """
    # 1. Validate API Key
    api_key = get_api_key()
    if not api_key or api_key == "YOUR_GEMINI_API_KEY":
        print("❌ Error: API key is not configured.")
        print("Please replace 'YOUR_GEMINI_API_KEY' in summarize.py with your actual Gemini API key,")
        print("or set the environment variable: export GEMINI_API_KEY='your_api_key'")
        sys.exit(1)

    # 2. Check if file exists
    if not os.path.exists(file_path):
        print(f"❌ Error: File not found at path '{file_path}'.")
        sys.exit(1)

    # 3. Read document content
    print(f"📄 Reading file: {file_path} ...")
    encodings = ["utf-8", "utf-8-sig", "utf-16", "cp1252", "latin1"]
    file_text = None
    for enc in encodings:
        try:
            with open(file_path, "r", encoding=enc) as f:
                file_text = f.read()
            print(f"✅ Successfully read using {enc}")
            break
        except UnicodeDecodeError:
            pass

    if file_text is None:
        raise ValueError("❌ Could not determine file encoding.")
        sys.exit(1)

    if not file_text.strip():
        print("⚠️ Warning: The file is empty.")
        return ""

    word_count = len(file_text.split())
    print(f"📊 Document read successfully ({word_count:,} words / {len(file_text):,} characters).")

    # 4. Initialize Gemini Client
    print("🚀 Initializing Gemini Client...")
    client = genai.Client(api_key=api_key)

    # 5. Formulate Prompt
    prompt = f"""You are an expert document summarizer.
Please read the following text carefully and provide a high-quality summary.

Structure your response with:
1. Executive Summary: A concise 2-3 sentence overview of the core topic and main takeaway.
2. Key Points: Bulleted list of the most critical facts, arguments, or insights.
3. Detailed Overview: A structured narrative breakdown of the key sections.

Document Content:
---
{file_text}
---
"""

    # 6. Call Gemini API
    print(f"🤖 Generating summary using model '{model_name}'...")
    try:
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
        )
        summary = response.text
    except Exception as e:
        print(f"❌ Gemini API request failed: {e}")
        sys.exit(1)

    return summary


def main():
    # Allow passing file path as a command line argument, or default to 'sample_document.txt'
    if len(sys.argv) > 1:
        target_file = sys.argv[1]
    else:
        target_file = "sample_document.txt"

    print("==========================================")
    print("        Gemini File Summarizer            ")
    print("==========================================")

    summary = summarize_file(target_file)

    if summary:
        print("\n" + "=" * 50)
        print("                SUMMARY                   ")
        print("=" * 50 + "\n")
        print(summary)
        print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
