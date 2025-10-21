import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from heapq import nlargest
import sys

# --- Setup NLTK ---
# You may need to run these downloads one time
# nltk.download('stopwords')
# nltk.download('punkt')

def summarize_text(text, num_sentences=3):
    
    stop_words = set(stopwords.words('english'))
    words = word_tokenize(text.lower())
    
    word_freq = {}
    for word in words:
        if word.isalnum() and word not in stop_words:
            word_freq[word] = word_freq.get(word, 0) + 1
            
    sentences = sent_tokenize(text)
    
    if not sentences:
        return "Input text is too short to summarize."

    sentence_scores = {}
    for sentence in sentences:
        sentence_words = word_tokenize(sentence.lower())
        score = 0
        for word in sentence_words:
            if word in word_freq:
                score += word_freq[word]
        sentence_scores[sentence] = score 
        
    summary_sentences = nlargest(num_sentences, sentence_scores, key=sentence_scores.get)
    
    ordered_summary_sentences = sorted(summary_sentences, key=lambda s: sentences.index(s))
    
    summary = ' '.join(ordered_summary_sentences)
    
    return summary

# --- Main execution ---
print("--- Text Summarizer ---")
print("Please paste the article you want to summarize.")
print("On Linux/macOS, press Ctrl+D when you are finished.")
print("On Windows, press Ctrl+Z then Enter when you are finished.")
print("--------------------------------------------------")

text_input = sys.stdin.read()

summary_result = summarize_text(text_input, 3) 

print("\n--- CONCISE SUMMARY ---")
print(summary_result)