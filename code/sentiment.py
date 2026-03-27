"""
sentiment.py

Provides functionality for analyzing the sentiment of text using TextBlob.
"""

from textblob import TextBlob

def analyze_sentiment(text: str) -> str:
    """
    Analyzes the sentiment of the provided text and returns a categorized result.
    
    Args:
        text (str): The input text to be analyzed.
        
    Returns:
        str: "Positive 😊" if polarity > 0
             "Negative 😡" if polarity < 0
             "Neutral 😐" if polarity == 0
    """
    # Create a TextBlob object 
    blob = TextBlob(text)
    
    # Calculate the sentiment polarity
    # polarity ranges from -1.0 (very negative) to 1.0 (very positive)
    polarity = blob.sentiment.polarity
    
    # Determine the sentiment category based on the polarity score
    if polarity > 0:
        return "Positive 😊"
    elif polarity < 0:
        return "Negative 😡"
    else:
        return "Neutral 😐"
