🌍 CSV Translator
A robust, privacy-focused web application that translates CSV files using a locally running Gemma LLM (or any OpenAI-compatible local model).

This tool is designed to handle batch processing, streaming downloads, and complex localization (translating regions/categories while transliterating names and localizing dates), all without sending your sensitive data to the cloud.

✨ Features
🔒 Local & Private: Runs entirely on your machine using a local LLM API (e.g., LM Studio, Ollama). No data leaves your network.

⚡ Real-Time Streaming: Downloads start immediately. No waiting for the entire file to process.

🧠 Universal Translation Logic:

Context Aware: Distinguishes between "West" (Region) and "Kanye West" (Name).

Full Localization: Converts dates (29 March, 2019 → 2019年3月29日) and formats numbers (1,000.00 → 1.000,00).

Transliteration: Converts names into the target script (e.g., "John" → "ジョン").

📝 CSV Structure Preservation: Ensures the output CSV has the exact same number of rows and columns as the input.

🌐 Multi-Language Support: Optimized for Arabic (RTL support with BOM), Japanese, Chinese, Spanish, and 50+ other languages.

📊 Batch Processing: Intelligently batches rows (Default: 15-75) to balance speed and context window limits.

🛠️ Prerequisites
Before running this project, ensure you have the following:

Python 3.8+ installed.

A Local LLM Server running.

Recommended: LM Studio or Ollama.

Model: Gemma-27b-it (Recommended) or Gemma-7b-it.

Local Server URL: Usually http://localhost:1234/v1 or http://localhost:11434/v1.

🚀 Installation
Clone the Repository (or create the folder structure):

Bash

mkdir gemma-translator
cd gemma-translator
Create a Virtual Environment (Optional but recommended):

Bash

python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
Install Dependencies: Create a requirements.txt file with the contents below, then run:

Bash

pip install -r requirements.txt
(Dependencies: flask, pandas, requests)

⚙️ Configuration
Open translate.py and update the API Configuration to match your local setup:

Python

# translate.py

# 1. Point this to your local server (LM Studio / Ollama)
(Example)
API_URL = "http://1000.1000/v1/completions" 

# 2. Exact name of the model you loaded
MODEL = "gemma-2-27b-it" 
Note: If using Ollama, the URL is typically http://localhost:11424/v1/completions and the model name is simply gemma:27b.

🏃‍♂️ Usage
Start the Server:

Bash

python app.py
You should see: Running on http://127.0.0.1:5000

Open the Web Interface: Go to http://127.0.0.1:5000 in your browser.

Translate a File:

Upload your .csv file (English).

Select your Target Language.

Click Translate.

The file will automatically start downloading (streamed_Language.csv).