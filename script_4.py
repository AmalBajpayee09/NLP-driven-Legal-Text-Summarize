# Create comprehensive README.md file
readme_content = """# NLP-driven Legal Text Summarizer

An advanced Natural Language Processing tool specifically designed for summarizing Indian court judgments using extractive summarization techniques.

## 🎯 Overview

This project implements a comprehensive legal document summarization system that processes Indian court judgments and generates concise, accurate summaries. The system uses state-of-the-art NLP techniques including TF-IDF, word frequency analysis, and legal-specific preprocessing to identify the most important sentences in legal documents.

## ✨ Features

- **Extractive Summarization**: Selects the most important sentences from original documents
- **Legal-Specific Processing**: Specialized preprocessing for legal document structure and terminology
- **Multiple Algorithms**: Choose between TF-IDF and frequency-based summarization methods
- **Advanced Preprocessing**: Tokenization, stopword removal, lemmatization using NLTK and spaCy
- **Flask Web Interface**: User-friendly web application for document upload and summarization
- **REST API**: RESTful API endpoint for programmatic access
- **Batch Processing**: Command-line tool for processing multiple documents
- **CSV Export**: Results saved in structured CSV format with case titles, full text, and summaries

## 🛠️ Technology Stack

- **Python 3.8+**: Core programming language
- **NLTK**: Natural Language Toolkit for text processing
- **spaCy**: Advanced NLP library for lemmatization and linguistic analysis
- **scikit-learn**: TF-IDF vectorization and similarity calculations
- **Flask**: Web framework for the user interface
- **Pandas**: Data manipulation and CSV generation
- **Bootstrap**: Frontend styling and responsive design

## 📦 Installation

### Prerequisites

Ensure you have Python 3.8 or higher installed on your system.

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/nlp-legal-text-summarizer.git
cd nlp-legal-text-summarizer
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\\Scripts\\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download Required Models

```bash
# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

# Download spaCy English model
python -m spacy download en_core_web_sm
```

## 🚀 Usage

### Command Line Interface

Process a folder containing legal documents:

```bash
python legal_summarizer.py --input sample_judgments --output results.csv --method tfidf --sentences 6
```

**Arguments:**
- `--input, -i`: Input folder containing .txt files (required)
- `--output, -o`: Output CSV file path (default: legal_summaries.csv)
- `--method, -m`: Summarization method - 'tfidf' or 'frequency' (default: tfidf)
- `--sentences, -s`: Number of sentences in summary, 5-7 recommended (default: 6)

### Web Interface

1. Start the Flask application:

```bash
python app.py
```

2. Open your browser and navigate to `http://localhost:5000`

3. Upload a legal document (.txt format) and configure summarization parameters

4. View the generated summary with the original document

### REST API

Send POST requests to the `/api/summarize` endpoint:

```bash
curl -X POST http://localhost:5000/api/summarize \\
  -H "Content-Type: application/json" \\
  -d '{
    "text": "Your legal document text here...",
    "method": "tfidf",
    "sentences": 6
  }'
```

## 📁 Project Structure

```
nlp-legal-text-summarizer/
├── legal_summarizer.py          # Main summarization module
├── app.py                       # Flask web application
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
├── sample_judgments/            # Sample legal documents
│   ├── ram_kumar_vs_maharashtra.txt
│   ├── priya_sharma_vs_union_india.txt
│   ├── abc_company_vs_xyz_industries.txt
│   ├── ravi_menon_vs_kerala.txt
│   └── simran_kaur_vs_punjab.txt
├── templates/                   # Flask HTML templates
│   ├── index.html              # Home page
│   ├── result.html             # Results page
│   └── about.html              # About page
└── output/                     # Generated summaries (created automatically)
```

## 🔧 How It Works

### 1. Text Preprocessing
- Removes legal citations and formatting artifacts
- Cleans special characters and normalizes whitespace
- Filters out legal-specific stop words
- Tokenizes text into sentences and words

### 2. Feature Extraction
- **TF-IDF Analysis**: Calculates term frequency-inverse document frequency scores
- **Word Frequency**: Computes normalized word frequency statistics
- **Position Scoring**: Gives higher weights to sentences at document beginning/end
- **Legal Keywords**: Identifies and weights legal terminology

### 3. Sentence Scoring
- Combines multiple scoring methods with weighted formula:
  - Content Score (50%): TF-IDF or frequency-based
  - Position Score (20%): Document position weighting
  - Legal Keywords (30%): Legal terminology importance

### 4. Summary Generation
- Ranks sentences by combined scores
- Selects top N sentences (5-7 recommended)
- Maintains original document order
- Generates coherent summary

## 📊 Sample Output

### Input Document
```
IN THE HIGH COURT OF BOMBAY
Criminal Appeal No. 123 of 2020
Ram Kumar vs. State of Maharashtra
[Full judgment text...]
```

### Generated Summary (6 sentences)
```
This criminal appeal arises out of the conviction and sentence passed by the Additional Sessions Judge, Mumbai whereby the appellant was convicted under Section 302 of the Indian Penal Code and sentenced to life imprisonment. The prosecution case is that the appellant had a quarrel with the deceased Suresh Patil over a property dispute and stabbed the deceased multiple times, causing his death. The prosecution examined 8 witnesses including the eye-witness Mohan Singh who testified that he saw the appellant stabbing the deceased. After careful consideration of the evidence on record, I find that the prosecution has proved its case beyond reasonable doubt. However, considering the appellant's young age and the fact that this is his first offence, I am inclined to reduce the sentence from life imprisonment to 20 years rigorous imprisonment. Accordingly, the appeal is partly allowed and the sentence is reduced to 20 years rigorous imprisonment.
```

## ⚙️ Configuration Options

### Summarization Methods
- **TF-IDF**: Uses term frequency-inverse document frequency for content scoring
- **Frequency**: Uses normalized word frequency for content scoring

### Summary Length
- **5 sentences**: Concise summary for quick overview
- **6 sentences**: Balanced summary (recommended)
- **7 sentences**: Detailed summary with more context

### Customization
Edit `legal_summarizer.py` to modify:
- Legal stop words list
- Scoring weights (content, position, keywords)
- Legal keyword dictionary
- Preprocessing rules

## 🎯 Supported Document Types

- Indian Supreme Court judgments
- High Court judgments  
- District Court orders
- Tribunal decisions
- Legal opinions and case studies

**Format Requirements:**
- Plain text (.txt) files
- UTF-8 encoding
- English language
- Structured legal document format

## 🧪 Testing

Test the system with provided sample judgments:

```bash
# Process sample documents
python legal_summarizer.py -i sample_judgments -o test_results.csv -m tfidf -s 6

# Check results
head -n 10 test_results.csv
```

## 🚨 Troubleshooting

### Common Issues

1. **spaCy model not found**:
   ```bash
   python -m spacy download en_core_web_sm
   ```

2. **NLTK data missing**:
   ```bash
   python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
   ```

3. **File encoding errors**:
   - Ensure files are saved in UTF-8 encoding
   - Check for special characters in file names

4. **Empty summaries**:
   - Verify input documents have sufficient content
   - Check that sentences are properly formatted
   - Increase sentence count parameter

### Memory Issues
For large documents or batch processing:
- Process files in smaller batches
- Increase system memory allocation
- Use frequency method instead of TF-IDF for large documents

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/improvement`)
5. Create Pull Request

## 📄 License

This project is licensed under the MIT License. See LICENSE file for details.

## 🙏 Acknowledgments

- NLTK team for natural language processing tools
- spaCy team for advanced NLP capabilities
- scikit-learn for machine learning algorithms
- Flask team for web framework
- Legal AI research community for inspiration and techniques

## 📞 Support

For questions, issues, or contributions:
- Create an issue on GitHub
- Email: your-email@example.com
- Documentation: Check this README and code comments

## 🔮 Future Enhancements

- Support for multiple Indian languages
- Abstractive summarization using transformer models
- Integration with legal databases
- Advanced legal entity recognition
- Sentiment analysis for legal opinions
- Automated case law citation extraction
- PDF document support
- Advanced visualization of legal concepts

---

**Built with ❤️ for the Indian legal community**
"""

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_content)

print("✓ Created comprehensive README.md with:")
print("  - Complete installation instructions")
print("  - Usage examples for CLI, web interface, and API")
print("  - Project structure overview")
print("  - Technical details and configuration options")
print("  - Troubleshooting guide")
print("  - Sample output examples")