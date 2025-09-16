@echo off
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
call venv\Scripts\activate.bat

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
echo 1. Activate the virtual environment: venv\Scripts\activate.bat
echo 2. Run the demo: python demo.py
echo 3. Start the web interface: python app.py
echo 4. Process documents: python legal_summarizer.py -i sample_judgments -o results.csv
pause
