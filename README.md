# Gemini File Summarizer

A Python script using the official Google GenAI SDK (`google-genai`) to summarize long text documents using Gemini models (e.g., `gemini-3.6-flash`).

## Prerequisites

- Python 3.9 or higher
- A Gemini API Key from [Google AI Studio](https://aistudio.google.com/)

## Installation

1. Install the official Google GenAI SDK:
   ```bash
   pip install -r requirements.txt
   ```
   *(or `pip install google-genai`)*

## Configuration

Open `summarize.py` and replace `"YOUR_GEMINI_API_KEY"` with your actual API key:

```python
API_KEY = "YOUR_ACTUAL_GEMINI_API_KEY"
```

Alternatively, you can set it as an environment variable:
```bash
export GEMINI_API_KEY="your_actual_api_key"
```

## Usage

### 1. Summarize default sample file
```bash
python summarize.py
```

### 2. Summarize any custom file
Pass the path to any text file as an argument:
```bash
python summarize.py path/to/your/document.txt
```
