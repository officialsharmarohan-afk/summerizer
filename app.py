import sys
from transformers import pipeline

def summarize_text(text):
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    summary = summarizer(text, max_length=130, min_length=30, do_sample=False)
    return summary[0]['summary_text']

if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "Generative AI is transforming industries by enabling new ways of working with automation, creativity, and intelligence."
    print("Summary:", summarize_text(text))
