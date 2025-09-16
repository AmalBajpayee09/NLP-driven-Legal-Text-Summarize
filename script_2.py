# Create Flask web application
flask_app_code = '''"""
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
'''

# Create Flask templates
index_template = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Legal Text Summarizer</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        .hero-section {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 60px 0;
        }
        .feature-box {
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
        <div class="container">
            <a class="navbar-brand" href="/">Legal Text Summarizer</a>
            <div class="navbar-nav ms-auto">
                <a class="nav-link" href="/">Home</a>
                <a class="nav-link" href="/about">About</a>
            </div>
        </div>
    </nav>

    <div class="hero-section">
        <div class="container text-center">
            <h1 class="display-4 mb-4">NLP-driven Legal Text Summarizer</h1>
            <p class="lead">Upload Indian court judgments and get AI-powered summaries in seconds</p>
        </div>
    </div>

    <div class="container mt-5">
        <div class="row">
            <div class="col-md-8 mx-auto">
                <div class="card">
                    <div class="card-header">
                        <h3>Upload Legal Document</h3>
                    </div>
                    <div class="card-body">
                        {% with messages = get_flashed_messages() %}
                            {% if messages %}
                                {% for message in messages %}
                                    <div class="alert alert-warning">{{ message }}</div>
                                {% endfor %}
                            {% endif %}
                        {% endwith %}

                        <form method="post" action="/upload" enctype="multipart/form-data">
                            <div class="mb-3">
                                <label for="file" class="form-label">Select Text File (.txt)</label>
                                <input type="file" class="form-control" id="file" name="file" accept=".txt" required>
                                <div class="form-text">Upload a legal judgment document in plain text format</div>
                            </div>

                            <div class="row">
                                <div class="col-md-6">
                                    <label for="method" class="form-label">Summarization Method</label>
                                    <select class="form-select" id="method" name="method">
                                        <option value="tfidf">TF-IDF Based</option>
                                        <option value="frequency">Frequency Based</option>
                                    </select>
                                </div>
                                <div class="col-md-6">
                                    <label for="sentences" class="form-label">Number of Sentences</label>
                                    <select class="form-select" id="sentences" name="sentences">
                                        <option value="5">5 sentences</option>
                                        <option value="6" selected>6 sentences</option>
                                        <option value="7">7 sentences</option>
                                    </select>
                                </div>
                            </div>

                            <div class="mt-4">
                                <button type="submit" class="btn btn-primary btn-lg w-100">
                                    Generate Summary
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            </div>
        </div>

        <div class="row mt-5">
            <div class="col-md-4">
                <div class="feature-box bg-light">
                    <h4>🎯 Extractive Summarization</h4>
                    <p>Uses advanced NLP techniques including TF-IDF and word frequency analysis to identify the most important sentences.</p>
                </div>
            </div>
            <div class="col-md-4">
                <div class="feature-box bg-light">
                    <h4>⚖️ Legal-Specific Processing</h4>
                    <p>Specialized preprocessing for legal documents with legal keyword recognition and case structure understanding.</p>
                </div>
            </div>
            <div class="col-md-4">
                <div class="feature-box bg-light">
                    <h4>📊 Multiple Algorithms</h4>
                    <p>Choose between TF-IDF and frequency-based methods, with position scoring and legal keyword weighting.</p>
                </div>
            </div>
        </div>
    </div>

    <footer class="bg-dark text-light text-center py-3 mt-5">
        <div class="container">
            <p>&copy; 2025 Legal Text Summarizer. Built with Python, NLTK, spaCy, and Flask.</p>
        </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>'''

result_template = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Summary Result - Legal Text Summarizer</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        .summary-box {
            background: #f8f9fa;
            border-left: 4px solid #007bff;
            padding: 20px;
            margin: 20px 0;
        }
        .full-text-box {
            max-height: 400px;
            overflow-y: auto;
            background: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
        }
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
        <div class="container">
            <a class="navbar-brand" href="/">Legal Text Summarizer</a>
            <div class="navbar-nav ms-auto">
                <a class="nav-link" href="/">Home</a>
                <a class="nav-link" href="/about">About</a>
            </div>
        </div>
    </nav>

    <div class="container mt-4">
        <div class="row">
            <div class="col-12">
                <div class="d-flex justify-content-between align-items-center mb-4">
                    <h2>Summarization Result</h2>
                    <a href="/" class="btn btn-secondary">Summarize Another Document</a>
                </div>

                <div class="card mb-4">
                    <div class="card-header">
                        <h4>{{ case_title }}</h4>
                        <small class="text-muted">
                            Method: {{ method.title() }} | Sentences: {{ sentences }}
                        </small>
                    </div>
                    <div class="card-body">
                        <div class="summary-box">
                            <h5>📄 Generated Summary</h5>
                            <p class="lead">{{ summary }}</p>
                        </div>
                    </div>
                </div>

                <div class="card">
                    <div class="card-header">
                        <h5>Original Document</h5>
                    </div>
                    <div class="card-body">
                        <div class="full-text-box">
                            <pre>{{ full_text }}</pre>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <footer class="bg-dark text-light text-center py-3 mt-5">
        <div class="container">
            <p>&copy; 2025 Legal Text Summarizer. Built with Python, NLTK, spaCy, and Flask.</p>
        </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>'''

about_template = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>About - Legal Text Summarizer</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
        <div class="container">
            <a class="navbar-brand" href="/">Legal Text Summarizer</a>
            <div class="navbar-nav ms-auto">
                <a class="nav-link" href="/">Home</a>
                <a class="nav-link active" href="/about">About</a>
            </div>
        </div>
    </nav>

    <div class="container mt-4">
        <div class="row">
            <div class="col-md-8 mx-auto">
                <h1>About Legal Text Summarizer</h1>
                
                <div class="card mt-4">
                    <div class="card-body">
                        <h3>Overview</h3>
                        <p>The NLP-driven Legal Text Summarizer is an advanced tool designed specifically for processing Indian court judgments. It uses state-of-the-art Natural Language Processing techniques to generate concise, accurate summaries of lengthy legal documents.</p>
                        
                        <h3>Features</h3>
                        <ul>
                            <li><strong>Extractive Summarization:</strong> Selects the most important sentences from the original document</li>
                            <li><strong>Legal-Specific Processing:</strong> Specialized for legal document structure and terminology</li>
                            <li><strong>Multiple Algorithms:</strong> TF-IDF and frequency-based methods</li>
                            <li><strong>Preprocessing Pipeline:</strong> Tokenization, stopword removal, lemmatization</li>
                            <li><strong>Web Interface:</strong> Easy-to-use Flask web application</li>
                            <li><strong>API Endpoint:</strong> RESTful API for integration</li>
                        </ul>
                        
                        <h3>Technology Stack</h3>
                        <ul>
                            <li><strong>Python:</strong> Core programming language</li>
                            <li><strong>NLTK:</strong> Natural Language Toolkit for text processing</li>
                            <li><strong>spaCy:</strong> Advanced NLP library for lemmatization and linguistic analysis</li>
                            <li><strong>scikit-learn:</strong> TF-IDF vectorization and similarity calculations</li>
                            <li><strong>Flask:</strong> Web framework for the user interface</li>
                            <li><strong>Bootstrap:</strong> Frontend styling and responsiveness</li>
                        </ul>
                        
                        <h3>How It Works</h3>
                        <ol>
                            <li><strong>Text Preprocessing:</strong> Cleans legal documents, removes citations and formatting</li>
                            <li><strong>Sentence Extraction:</strong> Identifies and extracts individual sentences</li>
                            <li><strong>Feature Calculation:</strong> Computes TF-IDF scores, word frequencies, and position weights</li>
                            <li><strong>Scoring:</strong> Combines multiple scoring methods with legal keyword recognition</li>
                            <li><strong>Selection:</strong> Ranks and selects top N sentences for the summary</li>
                            <li><strong>Output Generation:</strong> Maintains original order and generates final summary</li>
                        </ol>
                        
                        <h3>Supported Formats</h3>
                        <p>Currently supports plain text (.txt) files containing Indian court judgments. The system is optimized for English-language legal documents from Indian courts including Supreme Court, High Courts, and lower courts.</p>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <footer class="bg-dark text-light text-center py-3 mt-5">
        <div class="container">
            <p>&copy; 2025 Legal Text Summarizer. Built with Python, NLTK, spaCy, and Flask.</p>
        </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>'''

# Save Flask application and templates
with open('app.py', 'w') as f:
    f.write(flask_app_code)

# Create templates directory and files
os.makedirs('templates', exist_ok=True)

with open('templates/index.html', 'w') as f:
    f.write(index_template)

with open('templates/result.html', 'w') as f:
    f.write(result_template)

with open('templates/about.html', 'w') as f:
    f.write(about_template)

print("✓ Created Flask web application with templates")
print("  - app.py (Flask application)")
print("  - templates/index.html (Home page)")
print("  - templates/result.html (Results page)")
print("  - templates/about.html (About page)")