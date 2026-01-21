import requests
import re

# Local LLM Configuration
# http://100.1001.100/completions(example local environment)
API_URL = "http://10.71.98.127:1234/v1/completions"
MODEL = "translategemma-27b-it"

def translate_batch(csv_lines_list, target_language):
    # Join lines into one block
    input_block = "\n".join(csv_lines_list)

    # --- UNIVERSAL "TRANSLATE EVERYTHING" PROMPT ---
    # We explicitly tell the AI to convert Names, Numbers, and Dates.
    prompt_content = (
        f"Act as a professional localization expert. Translate the CSV data below from English to {target_language}.\n\n"
        "STRICT LOCALIZATION RULES:\n"
        "1. **General Text:** Translate all words, sentences, headers, and categories naturally.\n"
        "2. **People's Names:** TRANSLITERATE names into the target language's script or phonetic equivalent (e.g., convert 'John Smith' to 'ジョン・スミス' for Japanese, or 'Juan Smith' for Spanish if applicable). Do not leave them in English.\n"
        "3. **Dates:** CONVERT all dates to the standard format used in {target_language} (e.g., '2019年3月29日').\n"
        "4. **Numbers & Currency:** Localize formatting (e.g., change '1,000.00' to '1.000,00' if the language requires it). Transliterate currency names if needed, but keep the value accurate.\n"
        "5. **Structure:** Output ONLY the translated CSV data. Maintain the exact number of rows and commas.\n\n"
        f"{input_block}"
    )

    formatted_prompt = f"<start_of_turn>user\n{prompt_content}<end_of_turn>\n<start_of_turn>model\n"

    payload = {
        "model": MODEL,
        "prompt": formatted_prompt,
        "max_tokens": 8192,
        "temperature": 0.2, # Slightly higher to allow creative transliteration of names
        "stop": ["<end_of_turn>"]
    }

    headers = {"Content-Type": "application/json"}

    try:
        # 10 minute timeout
        response = requests.post(API_URL, headers=headers, json=payload, timeout=600)
        response.raise_for_status()
        
        result = response.json()
        translated_text = result['choices'][0]['text'].strip()

        # Clean up Markdown
        translated_text = re.sub(r'^```csv\s*', '', translated_text)
        translated_text = re.sub(r'^```\s*', '', translated_text)
        translated_text = re.sub(r'\s*```$', '', translated_text)

        return translated_text.split('\n')

    except Exception as e:
        print(f"Translation Error: {e}")
        return [f"{line},[ERROR]" for line in csv_lines_list]