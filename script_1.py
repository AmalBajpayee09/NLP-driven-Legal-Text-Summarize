# Create the complete NLP-driven Legal Text Summarizer project

import os
import pandas as pd
import json

# Create project structure
project_structure = {
    "NLP-driven-Legal-Text-Summarizer/": {
        "sample_judgments/": {},
        "src/": {},
        "output/": {},
        "app/": {},
        "requirements.txt": "",
        "README.md": ""
    }
}

# Create main legal_summarizer.py
legal_summarizer_code = '''"""
NLP-driven Legal Text Summarizer
A comprehensive tool for summarizing Indian court judgments using extractive summarization techniques.
"""

import os
import re
import pandas as pd
import nltk
import spacy
from collections import Counter, defaultdict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import argparse
from pathlib import Path

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    # Load spaCy model
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Please install spaCy English model: python -m spacy download en_core_web_sm")
    exit(1)

from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize


class LegalTextPreprocessor:
    """Handles preprocessing of legal documents"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        # Add legal-specific stop words
        legal_stop_words = {
            'hon', 'honble', 'honourable', 'mr', 'mrs', 'ms', 'dr', 'prof',
            'vs', 'versus', 'and', 'ors', 'respondent', 'appellant', 'petitioner',
            'coram', 'judgment', 'judgement', 'order', 'dated', 'case', 'no',
            'civil', 'criminal', 'writ', 'petition', 'appeal', 'court', 'high',
            'supreme', 'district', 'sessions', 'additional', 'chief', 'justice',
            'learned', 'para', 'paragraph', 'section', 'act', 'constitution',
            'article', 'clause', 'sub', 'proviso', 'explanation'
        }
        self.stop_words.update(legal_stop_words)
    
    def clean_text(self, text):
        """Basic text cleaning"""
        # Remove case citations and legal formatting
        text = re.sub(r'\\b\\d{4}\\s*SC\\w*\\s*\\d+', '', text)  # Remove SC citations
        text = re.sub(r'\\b\\d{4}\\s*\\d+\\s*SCC\\s*\\d+', '', text)  # Remove SCC citations
        text = re.sub(r'\\([^)]*\\)', '', text)  # Remove content in parentheses
        text = re.sub(r'\\d+\\.', '', text)  # Remove paragraph numbers
        text = re.sub(r'[^a-zA-Z0-9\\s\\.]', ' ', text)  # Keep only alphanumeric and basic punctuation
        text = re.sub(r'\\s+', ' ', text)  # Multiple spaces to single space
        return text.strip()
    
    def extract_sentences(self, text):
        """Extract sentences from text"""
        sentences = sent_tokenize(text)
        # Filter out very short sentences
        return [s for s in sentences if len(s.split()) > 5]
    
    def preprocess_sentence(self, sentence):
        """Preprocess individual sentence"""
        # Clean the sentence
        sentence = self.clean_text(sentence)
        
        # Tokenize
        words = word_tokenize(sentence.lower())
        
        # Remove stop words and short words
        filtered_words = [word for word in words if word not in self.stop_words and len(word) > 2]
        
        # Lemmatization using spaCy
        doc = nlp(' '.join(filtered_words))
        lemmatized_words = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct]
        
        return lemmatized_words


class LegalSummarizer:
    """Main summarization class using extractive techniques"""
    
    def __init__(self, num_sentences=6):
        self.preprocessor = LegalTextPreprocessor()
        self.num_sentences = num_sentences
    
    def extract_case_title(self, text):
        """Extract case title from legal document"""
        lines = text.split('\\n')
        for line in lines[:10]:  # Check first 10 lines
            if 'vs' in line.lower() or 'versus' in line.lower():
                # Clean and format the title
                title = re.sub(r'\\s+', ' ', line.strip())
                return title[:100]  # Limit length
        return "Unknown Case"
    
    def calculate_sentence_scores_tfidf(self, sentences, processed_sentences):
        """Calculate sentence importance using TF-IDF"""
        if not processed_sentences:
            return {}
        
        # Create documents for TF-IDF (join words back to sentences)
        documents = [' '.join(words) for words in processed_sentences if words]
        
        if not documents:
            return {}
        
        # Calculate TF-IDF
        vectorizer = TfidfVectorizer(max_features=1000, ngram_range=(1, 2))
        tfidf_matrix = vectorizer.fit_transform(documents)
        
        # Calculate sentence scores as sum of TF-IDF scores
        sentence_scores = {}
        for i, sentence in enumerate(sentences):
            if i < len(documents):
                score = np.sum(tfidf_matrix[i].toarray())
                sentence_scores[sentence] = score
        
        return sentence_scores
    
    def calculate_sentence_scores_frequency(self, sentences, processed_sentences):
        """Calculate sentence importance using word frequency"""
        # Calculate word frequencies
        word_freq = Counter()
        for words in processed_sentences:
            word_freq.update(words)
        
        # Normalize frequencies
        max_freq = max(word_freq.values()) if word_freq else 1
        for word in word_freq:
            word_freq[word] = word_freq[word] / max_freq
        
        # Calculate sentence scores
        sentence_scores = {}
        for i, sentence in enumerate(sentences):
            if i < len(processed_sentences):
                words = processed_sentences[i]
                score = sum(word_freq.get(word, 0) for word in words)
                sentence_scores[sentence] = score / len(words) if words else 0
        
        return sentence_scores
    
    def get_position_scores(self, sentences):
        """Give higher scores to sentences at beginning and end"""
        position_scores = {}
        total_sentences = len(sentences)
        
        for i, sentence in enumerate(sentences):
            # Higher score for beginning and end
            if i < total_sentences * 0.1:  # First 10%
                position_scores[sentence] = 1.0
            elif i > total_sentences * 0.9:  # Last 10%
                position_scores[sentence] = 0.8
            else:
                position_scores[sentence] = 0.3
        
        return position_scores
    
    def get_legal_keyword_scores(self, sentences):
        """Score sentences based on legal keywords"""
        legal_keywords = {
            'held', 'decided', 'ruled', 'concluded', 'finds', 'observed',
            'directed', 'ordered', 'dismissed', 'allowed', 'granted',
            'constitutional', 'fundamental', 'rights', 'violation', 
            'evidence', 'facts', 'law', 'statute', 'precedent',
            'conviction', 'sentence', 'appeal', 'petition', 'case'
        }
        
        keyword_scores = {}
        for sentence in sentences:
            words = sentence.lower().split()
            score = sum(1 for word in words if word in legal_keywords)
            keyword_scores[sentence] = score / len(words) if words else 0
        
        return keyword_scores
    
    def summarize(self, text, method='tfidf'):
        """Generate extractive summary"""
        # Extract case title
        case_title = self.extract_case_title(text)
        
        # Extract sentences
        sentences = self.preprocessor.extract_sentences(text)
        
        if len(sentences) <= self.num_sentences:
            return {
                'case_title': case_title,
                'full_text': text,
                'summary': ' '.join(sentences),
                'summary_sentences': sentences
            }
        
        # Preprocess sentences
        processed_sentences = [
            self.preprocessor.preprocess_sentence(sentence) 
            for sentence in sentences
        ]
        
        # Calculate different types of scores
        if method == 'tfidf':
            content_scores = self.calculate_sentence_scores_tfidf(sentences, processed_sentences)
        else:
            content_scores = self.calculate_sentence_scores_frequency(sentences, processed_sentences)
        
        position_scores = self.get_position_scores(sentences)
        keyword_scores = self.get_legal_keyword_scores(sentences)
        
        # Combine scores with weights
        final_scores = {}
        for sentence in sentences:
            content_score = content_scores.get(sentence, 0)
            position_score = position_scores.get(sentence, 0)
            keyword_score = keyword_scores.get(sentence, 0)
            
            # Weighted combination
            final_scores[sentence] = (
                0.5 * content_score + 
                0.2 * position_score + 
                0.3 * keyword_score
            )
        
        # Select top sentences
        top_sentences = sorted(final_scores.items(), key=lambda x: x[1], reverse=True)
        selected_sentences = [sentence for sentence, score in top_sentences[:self.num_sentences]]
        
        # Maintain original order
        summary_sentences = []
        for sentence in sentences:
            if sentence in selected_sentences:
                summary_sentences.append(sentence)
        
        summary = ' '.join(summary_sentences)
        
        return {
            'case_title': case_title,
            'full_text': text,
            'summary': summary,
            'summary_sentences': summary_sentences
        }


def process_folder(input_folder, output_path, method='tfidf', num_sentences=6):
    """Process all text files in a folder"""
    summarizer = LegalSummarizer(num_sentences=num_sentences)
    results = []
    
    # Process all .txt files in the folder
    input_path = Path(input_folder)
    txt_files = list(input_path.glob('*.txt'))
    
    if not txt_files:
        print(f"No .txt files found in {input_folder}")
        return
    
    print(f"Processing {len(txt_files)} files...")
    
    for file_path in txt_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
            
            result = summarizer.summarize(text, method=method)
            results.append(result)
            
            print(f"Processed: {file_path.name}")
            
        except Exception as e:
            print(f"Error processing {file_path.name}: {str(e)}")
    
    # Save results to CSV
    if results:
        df = pd.DataFrame(results)
        df.to_csv(output_path, index=False)
        print(f"\\nResults saved to: {output_path}")
        print(f"Processed {len(results)} documents")
    
    return results


def main():
    parser = argparse.ArgumentParser(description='NLP-driven Legal Text Summarizer')
    parser.add_argument('--input', '-i', required=True, help='Input folder containing .txt files')
    parser.add_argument('--output', '-o', default='legal_summaries.csv', help='Output CSV file path')
    parser.add_argument('--method', '-m', choices=['tfidf', 'frequency'], default='tfidf', 
                       help='Summarization method')
    parser.add_argument('--sentences', '-s', type=int, default=6, 
                       help='Number of sentences in summary (5-7 recommended)')
    
    args = parser.parse_args()
    
    # Validate sentences count
    if not 5 <= args.sentences <= 7:
        print("Warning: Recommended sentence count is 5-7")
    
    # Process the folder
    process_folder(args.input, args.output, args.method, args.sentences)


if __name__ == "__main__":
    main()
'''

# Save the main summarizer code
with open('legal_summarizer.py', 'w') as f:
    f.write(legal_summarizer_code)

print("✓ Created legal_summarizer.py - Main NLP summarization module")