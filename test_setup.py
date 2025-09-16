"""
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
        print("❌ NLTK data missing. Run: python -c \"import nltk; nltk.download('punkt'); nltk.download('stopwords')\"")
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

    print("\n📊 Test Results:")
    if all(results):
        print("🎉 All tests passed! System is ready to use.")
    else:
        print("⚠️  Some tests failed. Please check the installation.")

    return all(results)

if __name__ == "__main__":
    run_tests()
