# Create a demo script to test the summarizer
demo_code = '''"""
Demo script to test the Legal Text Summarizer
This script demonstrates the functionality with sample documents
"""

import sys
import os
import pandas as pd
from pathlib import Path

# Import the legal summarizer
try:
    from legal_summarizer import LegalSummarizer, process_folder
except ImportError:
    print("Error: Could not import legal_summarizer module")
    print("Make sure legal_summarizer.py is in the same directory")
    sys.exit(1)

def run_demo():
    """Run demonstration of the legal text summarizer"""
    print("🏛️  NLP-driven Legal Text Summarizer Demo")
    print("=" * 50)
    
    # Check if sample judgments exist
    sample_dir = Path("sample_judgments")
    if not sample_dir.exists() or not list(sample_dir.glob("*.txt")):
        print("❌ No sample judgment files found!")
        print("Please make sure the sample_judgments/ directory contains .txt files")
        return
    
    # Initialize summarizer
    print("\\n🔧 Initializing Legal Text Summarizer...")
    summarizer = LegalSummarizer(num_sentences=6)
    
    # Process individual file
    print("\\n📄 Processing individual document...")
    sample_file = list(sample_dir.glob("*.txt"))[0]
    
    with open(sample_file, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Test TF-IDF method
    print(f"\\n📊 Testing TF-IDF method on: {sample_file.name}")
    result_tfidf = summarizer.summarize(text, method='tfidf')
    
    print(f"\\n📋 Case Title: {result_tfidf['case_title']}")
    print(f"📏 Original Length: {len(text)} characters")
    print(f"📏 Summary Length: {len(result_tfidf['summary'])} characters")
    print(f"📈 Compression Ratio: {len(result_tfidf['summary'])/len(text):.2%}")
    
    print("\\n✨ Generated Summary (TF-IDF):")
    print("-" * 40)
    print(result_tfidf['summary'])
    
    # Test frequency method
    print("\\n🔢 Testing Frequency method...")
    result_freq = summarizer.summarize(text, method='frequency')
    
    print("\\n✨ Generated Summary (Frequency):")
    print("-" * 40)
    print(result_freq['summary'])
    
    # Process all files in batch
    print("\\n🗂️  Processing all sample documents in batch...")
    output_file = "demo_results.csv"
    
    try:
        results = process_folder("sample_judgments", output_file, method='tfidf', num_sentences=6)
        
        if results:
            print(f"\\n✅ Batch processing completed!")
            print(f"📊 Processed {len(results)} documents")
            print(f"💾 Results saved to: {output_file}")
            
            # Display summary statistics
            df = pd.read_csv(output_file)
            print("\\n📈 Summary Statistics:")
            print(f"   • Average original length: {df['full_text'].str.len().mean():.0f} characters")
            print(f"   • Average summary length: {df['summary'].str.len().mean():.0f} characters")
            print(f"   • Average compression ratio: {(df['summary'].str.len() / df['full_text'].str.len()).mean():.2%}")
            
            print("\\n📋 Processed Cases:")
            for i, title in enumerate(df['case_title'], 1):
                print(f"   {i}. {title}")
        
    except Exception as e:
        print(f"❌ Error in batch processing: {str(e)}")
    
    # Test different sentence counts
    print("\\n🔢 Testing different summary lengths...")
    for sentences in [5, 6, 7]:
        test_summarizer = LegalSummarizer(num_sentences=sentences)
        result = test_summarizer.summarize(text, method='tfidf')
        print(f"\\n📏 {sentences} sentences: {len(result['summary'])} characters")
    
    print("\\n🎉 Demo completed successfully!")
    print("\\nNext steps:")
    print("1. Try the web interface: python app.py")
    print("2. Process your own documents: python legal_summarizer.py -i your_folder -o results.csv")
    print("3. Explore the generated demo_results.csv file")

if __name__ == "__main__":
    run_demo()
'''

with open('demo.py', 'w') as f:
    f.write(demo_code)

# Create a setup script for easy installation
setup_script = '''#!/bin/bash
# Setup script for NLP-driven Legal Text Summarizer

echo "🏛️  Setting up NLP-driven Legal Text Summarizer..."

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "📋 Python version: $python_version"

# Create virtual environment
echo "🔧 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Download NLTK data
echo "📚 Downloading NLTK data..."
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

# Download spaCy model
echo "🧠 Downloading spaCy English model..."
python -m spacy download en_core_web_sm

echo "✅ Setup completed successfully!"
echo ""
echo "To get started:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Run the demo: python demo.py"
echo "3. Start the web interface: python app.py"
echo "4. Process documents: python legal_summarizer.py -i sample_judgments -o results.csv"
'''

with open('setup.sh', 'w') as f:
    f.write(setup_script)

# Make setup script executable (on Unix systems)
try:
    os.chmod('setup.sh', 0o755)
except:
    pass

# Create Windows batch setup script
setup_bat = '''@echo off
echo 🏛️  Setting up NLP-driven Legal Text Summarizer...

REM Check Python
python --version
if %errorlevel% neq 0 (
    echo ❌ Python not found! Please install Python 3.8 or higher
    pause
    exit /b 1
)

REM Create virtual environment
echo 🔧 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\\Scripts\\activate.bat

REM Install dependencies
echo 📦 Installing dependencies...
pip install -r requirements.txt

REM Download NLTK data
echo 📚 Downloading NLTK data...
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

REM Download spaCy model
echo 🧠 Downloading spaCy English model...
python -m spacy download en_core_web_sm

echo ✅ Setup completed successfully!
echo.
echo To get started:
echo 1. Activate the virtual environment: venv\\Scripts\\activate.bat
echo 2. Run the demo: python demo.py
echo 3. Start the web interface: python app.py
echo 4. Process documents: python legal_summarizer.py -i sample_judgments -o results.csv
pause
'''

with open('setup.bat', 'w') as f:
    f.write(setup_bat)

print("✓ Created additional project files:")
print("  - demo.py (Demonstration script)")
print("  - setup.sh (Unix/Linux setup script)")
print("  - setup.bat (Windows setup script)")

# Create a simple test script
test_script = '''"""
Simple test script for the Legal Text Summarizer
"""

def test_imports():
    """Test if all required modules can be imported"""
    try:
        import nltk
        import spacy
        import pandas as pd
        import numpy as np
        from sklearn.feature_extraction.text import TfidfVectorizer
        print("✅ All required modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_nltk_data():
    """Test if NLTK data is available"""
    try:
        import nltk
        nltk.data.find('tokenizers/punkt')
        nltk.data.find('corpora/stopwords')
        print("✅ NLTK data available")
        return True
    except LookupError:
        print("❌ NLTK data missing. Run: python -c \\"import nltk; nltk.download('punkt'); nltk.download('stopwords')\\"")
        return False

def test_spacy_model():
    """Test if spaCy model is available"""
    try:
        import spacy
        nlp = spacy.load("en_core_web_sm")
        print("✅ spaCy English model available")
        return True
    except OSError:
        print("❌ spaCy model missing. Run: python -m spacy download en_core_web_sm")
        return False

def run_tests():
    """Run all tests"""
    print("🧪 Running Legal Text Summarizer Tests...")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_nltk_data,
        test_spacy_model
    ]
    
    results = []
    for test in tests:
        result = test()
        results.append(result)
    
    print("\\n📊 Test Results:")
    if all(results):
        print("🎉 All tests passed! System is ready to use.")
    else:
        print("⚠️  Some tests failed. Please check the installation.")
    
    return all(results)

if __name__ == "__main__":
    run_tests()
'''

with open('test_setup.py', 'w') as f:
    f.write(test_script)

print("  - test_setup.py (Installation test script)")

print("\n🎉 NLP-driven Legal Text Summarizer project created successfully!")
print("\nProject includes:")
print("📁 Complete source code with legal_summarizer.py")
print("🌐 Flask web application with responsive UI") 
print("📄 5 sample Indian court judgment files")
print("📚 Comprehensive documentation and README")
print("🛠️ Setup scripts for easy installation")
print("🧪 Demo and test scripts")
print("📦 Requirements file with all dependencies")