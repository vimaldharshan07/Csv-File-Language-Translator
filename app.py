from flask import Flask, render_template, request, Response, stream_with_context
import pandas as pd
import translate  # Importing your translate.py

app = Flask(__name__)

# Batch size: 15 rows is safe for local LLMs
BATCH_SIZE = 15

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate_file():
    if 'file' not in request.files:
        return "No file uploaded", 400
    
    file = request.files['file']
    target_lang = request.form.get('language')
    
    if not file or file.filename == '':
        return "No selected file", 400

    try:
        df = pd.read_csv(file)
    except Exception as e:
        return f"Error reading CSV: {e}", 400

    def generate():
        # --- CRITICAL FIX FOR ARABIC ---
        # We yield the "Byte Order Mark" (BOM) first. 
        # This tells Excel: "Hey, this file is UTF-8. Display Arabic correctly."
        yield '\ufeff' 
        
        total_rows = len(df)
        
        # 1. Translate the Header Row
        header_list = df.columns.tolist()
        header_str = ",".join(header_list)
        
        # We send the header to the LLM so "Region" becomes "المنطقة"
        translated_header_list = translate.translate_batch([header_str], target_lang)
        
        # Safety: If LLM fails to translate header, use original
        if translated_header_list and len(translated_header_list) > 0:
            yield translated_header_list[0] + "\n"
        else:
            yield header_str + "\n"
        
        print(f"--- Started Job: {total_rows} rows ---")

        # 2. Loop through data
        for i in range(0, total_rows, BATCH_SIZE):
            end_index = min(i + BATCH_SIZE, total_rows)
            batch_df = df.iloc[i : end_index]
            
            # Convert batch to CSV format
            csv_block = batch_df.to_csv(header=False, index=False)
            csv_lines = csv_block.strip().split('\n')
            
            # Translate
            translated_batch = translate.translate_batch(csv_lines, target_lang)
            
            # Alignment Safety
            if len(translated_batch) != len(csv_lines):
                translated_batch = translated_batch[:len(csv_lines)]
                while len(translated_batch) < len(csv_lines):
                    translated_batch.append("")

            # Stream result
            for line in translated_batch:
                yield line + "\n"

    # Set encoding to utf-8 explicitly in headers
    return Response(
        stream_with_context(generate()),
        mimetype='text/csv; charset=utf-8-sig', 
        headers={"Content-Disposition": f"attachment;filename=translated_{target_lang}.csv"}
    )

if __name__ == '__main__':
    app.run(debug=True, port=5000, threaded=True)