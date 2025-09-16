"""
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
    print("\n🔧 Initializing Legal Text Summarizer...")
    summarizer = LegalSummarizer(num_sentences=6)

    # Process individual file
    print("\n📄 Processing individual document...")
    sample_file = list(sample_dir.glob("*.txt"))[0]

    with open(sample_file, 'r', encoding='utf-8') as f:
        text = f.read()

    # Test TF-IDF method
    print(f"\n📊 Testing TF-IDF method on: {sample_file.name}")
    result_tfidf = summarizer.summarize(text, method='tfidf')

    print(f"\n📋 Case Title: {result_tfidf['case_title']}")
    print(f"📏 Original Length: {len(text)} characters")
    print(f"📏 Summary Length: {len(result_tfidf['summary'])} characters")
    print(f"📈 Compression Ratio: {len(result_tfidf['summary'])/len(text):.2%}")

    print("\n✨ Generated Summary (TF-IDF):")
    print("-" * 40)
    print(result_tfidf['summary'])

    # Test frequency method
    print("\n🔢 Testing Frequency method...")
    result_freq = summarizer.summarize(text, method='frequency')

    print("\n✨ Generated Summary (Frequency):")
    print("-" * 40)
    print(result_freq['summary'])

    # Process all files in batch
    print("\n🗂️  Processing all sample documents in batch...")
    output_file = "demo_results.csv"

    try:
        results = process_folder("sample_judgments", output_file, method='tfidf', num_sentences=6)

        if results:
            print(f"\n✅ Batch processing completed!")
            print(f"📊 Processed {len(results)} documents")
            print(f"💾 Results saved to: {output_file}")

            # Display summary statistics
            df = pd.read_csv(output_file)
            print("\n📈 Summary Statistics:")
            print(f"   • Average original length: {df['full_text'].str.len().mean():.0f} characters")
            print(f"   • Average summary length: {df['summary'].str.len().mean():.0f} characters")
            print(f"   • Average compression ratio: {(df['summary'].str.len() / df['full_text'].str.len()).mean():.2%}")

            print("\n📋 Processed Cases:")
            for i, title in enumerate(df['case_title'], 1):
                print(f"   {i}. {title}")

    except Exception as e:
        print(f"❌ Error in batch processing: {str(e)}")

    # Test different sentence counts
    print("\n🔢 Testing different summary lengths...")
    for sentences in [5, 6, 7]:
        test_summarizer = LegalSummarizer(num_sentences=sentences)
        result = test_summarizer.summarize(text, method='tfidf')
        print(f"\n📏 {sentences} sentences: {len(result['summary'])} characters")

    print("\n🎉 Demo completed successfully!")
    print("\nNext steps:")
    print("1. Try the web interface: python app.py")
    print("2. Process your own documents: python legal_summarizer.py -i your_folder -o results.csv")
    print("3. Explore the generated demo_results.csv file")

if __name__ == "__main__":
    run_demo()
