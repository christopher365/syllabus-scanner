from flask import Flask, render_template, request, jsonify
from ai_engine import extract_dates
from pypdf import PdfReader # Import the new tool
import io # Helps us handle files in memory

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/scan', methods=['POST'])
def scan_endpoint():
    # 1. Check if the user actually sent a file
    if 'file' not in request.files:
        return jsonify({"dates": "Error: No file uploaded"})
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({"dates": "Error: No file selected"})

    # 2. Process the PDF
    try:
        # 'pypdf' reads the binary stream directly
        pdf = PdfReader(file)
        text = ""
        
        # Loop through every page and grab the text
        for page in pdf.pages:
            text += page.extract_text() + "\n"
            
        # 3. Send the extracted text to the AI
        ai_result = extract_dates(text)
        
        return jsonify({"dates": ai_result})

    except Exception as e:
        return jsonify({"dates": f"Error processing PDF: {str(e)}"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)