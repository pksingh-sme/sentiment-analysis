import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from transformers import pipeline
import logging
from typing import List, Dict
from datetime import datetime

logger = logging.getLogger(__name__)

class SentimentAnalyzer:
    def __init__(self):
        """
        Initialize the sentiment analyzer with a pre-trained BERT model
        """
        try:
            # Using a pre-trained BERT model for sentiment analysis
            # You can replace this with a fine-tuned model if you have one
            model_name = "nlptown/bert-base-multilingual-uncased-sentiment"
            
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
            
            # Create a sentiment analysis pipeline
            self.analyzer = pipeline(
                "sentiment-analysis",
                model=self.model,
                tokenizer=self.tokenizer,
                device=0 if torch.cuda.is_available() else -1,  # Use GPU if available
                truncation=True,  # Truncate long sequences
                max_length=512   # Maximum sequence length for BERT
            )
            
            logger.info("Sentiment analyzer initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize sentiment analyzer: {str(e)}")
            raise

    def analyze_sentiment(self, text: str) -> Dict:
        """
        Analyze sentiment of a single text
        
        Args:
            text (str): Text to analyze
            
        Returns:
            Dict: Sentiment result with label and confidence
        """
        try:
            # Truncate text if it's too long to prevent tensor size errors
            max_length = 512
            if len(text) > max_length:
                text = text[:max_length]
            
            result = self.analyzer(text)[0]
            
            # Convert label to our standard format
            # The model returns labels like "5 stars" or "1 star"
            label = result['label']
            if 'star' in label:
                stars = int(label.split()[0])
                if stars >= 4:
                    sentiment = "positive"
                elif stars <= 2:
                    sentiment = "negative"
                else:
                    sentiment = "neutral"
            else:
                # For other models that return POSITIVE/NEGATIVE
                sentiment = label.lower()
            
            return {
                "text": text,
                "sentiment": sentiment,
                "confidence": result['score'],
                "timestamp": datetime.now()
            }
        except Exception as e:
            logger.error(f"Error analyzing sentiment: {str(e)}")
            raise

    def analyze_batch(self, texts: List[str]) -> List[Dict]:
        """
        Analyze sentiment for a batch of texts
        
        Args:
            texts (List[str]): List of texts to analyze
            
        Returns:
            List[Dict]: List of sentiment results
        """
        results = []
        for text in texts:
            try:
                result = self.analyze_sentiment(text)
                results.append(result)
            except Exception as e:
                logger.error(f"Error analyzing text '{text}': {str(e)}")
                # Add error result
                results.append({
                    "text": text,
                    "sentiment": "error",
                    "confidence": 0.0,
                    "timestamp": datetime.now(),
                    "error": str(e)
                })
        return results