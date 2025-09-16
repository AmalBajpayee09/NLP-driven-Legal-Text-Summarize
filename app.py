"""
Flask Web Application for Legal Text Summarizer
Provides a web interface for uploading and summarizing legal documents.
"""

from flask import Flask, request, render_template, jsonify, send_file, flash, redirect, url_for
import os
import tempfile
from pathlib import Path
import sys

# Add the src directory to path to import legal_summarizer
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

try:
    from legal_summarizer import LegalSummarizer
except ImportError:
    print("Error: Could not import legal_summarizer. Make sure it's in the src/ directory.")
    exit(1)

app = Flask(__name__)
app.secret_key = 'legal-summarizer-secret-key'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    """Home page with upload form"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and summarization"""
    if 'file' not in request.files:
        flash('No file selected')
        return redirect(request.url)

    file = request.files['file']

    if file.filename == '':
        flash('No file selected')
        return redirect(request.url)

    if file and file.filename.endswith('.txt'):
        try:
            # Read file content
            content = file.read().decode('utf-8')

            # Get parameters from form
            method = request.form.get('method', 'tfidf')
            num_sentences = int(request.form.get('sentences', 6))

            # Initialize summarizer
            summarizer = LegalSummarizer(num_sentences=num_sentences)

            # Generate summary
            result = summarizer.summarize(content, method=method)

            return render_template('result.html', 
                                 case_title=result['case_title'],
                                 summary=result['summary'],
                                 full_text=result['full_text'],
                                 method=method,
                                 sentences=num_sentences)

        except Exception as e:
            flash(f'Error processing file: {str(e)}')
            return redirect(url_for('index'))

    else:
        flash('Please upload a .txt file')
        return redirect(url_for('index'))

@app.route('/api/summarize', methods=['POST'])
def api_summarize():
    """API endpoint for summarization"""
    try:
        data = request.get_json()

        if not data or 'text' not in data:
            return jsonify({'error': 'No text provided'}), 400

        text = data['text']
        method = data.get('method', 'tfidf')
        num_sentences = data.get('sentences', 6)

        summarizer = LegalSummarizer(num_sentences=num_sentences)
        result = summarizer.summarize(text, method=method)

        return jsonify({
            'case_title': result['case_title'],
            'summary': result['summary'],
            'method': method,
            'sentences': num_sentences
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/about')
def about():
    """About page with information about the tool"""
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
