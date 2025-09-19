import React, { useState } from 'react';
import { sentimentService, SentimentResult } from '../services/api';

const SentimentAnalyzer: React.FC = () => {
  const [inputText, setInputText] = useState('');
  const [batchInputs, setBatchInputs] = useState<string[]>(['', '', '']);
  const [result, setResult] = useState<SentimentResult | null>(null);
  const [batchResults, setBatchResults] = useState<SentimentResult[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [activeTab, setActiveTab] = useState<'single' | 'batch'>('single');

  const analyzeSentiment = async () => {
    if (!inputText.trim()) {
      setError('Please enter some text to analyze');
      return;
    }

    setLoading(true);
    setError(null);
    
    try {
      const response = await sentimentService.analyzeSentiment({
        text: inputText
      });
      
      setResult(response.data.result);
      setBatchResults([]);
    } catch (err) {
      setError('Failed to analyze sentiment. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const analyzeBatchSentiment = async () => {
    const nonEmptyInputs = batchInputs.filter(input => input.trim() !== '');
    if (nonEmptyInputs.length === 0) {
      setError('Please enter at least one text to analyze');
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);
    
    try {
      const response = await sentimentService.analyzeBatch({
        texts: nonEmptyInputs
      });
      
      setBatchResults(response.data.results);
    } catch (err) {
      setError('Failed to analyze sentiment. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const addBatchInput = () => {
    setBatchInputs([...batchInputs, '']);
  };

  const removeBatchInput = (index: number) => {
    if (batchInputs.length > 1) {
      const newInputs = [...batchInputs];
      newInputs.splice(index, 1);
      setBatchInputs(newInputs);
    }
  };

  const updateBatchInput = (index: number, value: string) => {
    const newInputs = [...batchInputs];
    newInputs[index] = value;
    setBatchInputs(newInputs);
  };

  const getSentimentColor = (sentiment: string) => {
    switch (sentiment.toLowerCase()) {
      case 'positive':
        return '#4caf50';
      case 'negative':
        return '#f44336';
      case 'neutral':
        return '#ff9800';
      default:
        return '#9e9e9e';
    }
  };

  return (
    <div className="sentiment-analyzer">
      <h2>Sentiment Analysis</h2>
      
      <div className="tab-navigation">
        <button 
          className={activeTab === 'single' ? 'active' : ''}
          onClick={() => setActiveTab('single')}
        >
          Single Analysis
        </button>
        <button 
          className={activeTab === 'batch' ? 'active' : ''}
          onClick={() => setActiveTab('batch')}
        >
          Batch Analysis
        </button>
      </div>

      {activeTab === 'single' ? (
        <div className="single-analysis">
          <div className="input-section">
            <textarea
              value={inputText}
              onChange={(e) => setInputText(e.target.value)}
              placeholder="Enter customer feedback to analyze..."
              rows={5}
              cols={50}
            />
            <br />
            <button onClick={analyzeSentiment} disabled={loading}>
              {loading ? 'Analyzing...' : 'Analyze Sentiment'}
            </button>
          </div>
        </div>
      ) : (
        <div className="batch-analysis">
          <div className="batch-inputs">
            <h3>Enter multiple feedback texts:</h3>
            {batchInputs.map((input, index) => (
              <div key={index} className="batch-input-row">
                <textarea
                  value={input}
                  onChange={(e) => updateBatchInput(index, e.target.value)}
                  placeholder={`Feedback text ${index + 1}...`}
                  rows={3}
                  cols={50}
                />
                {batchInputs.length > 1 && (
                  <button 
                    className="remove-btn"
                    onClick={() => removeBatchInput(index)}
                    type="button"
                  >
                    Remove
                  </button>
                )}
              </div>
            ))}
            <div className="batch-actions">
              <button onClick={addBatchInput} type="button">
                Add Another Text
              </button>
              <button 
                onClick={analyzeBatchSentiment} 
                disabled={loading}
                type="button"
              >
                {loading ? 'Analyzing...' : 'Analyze All Sentiments'}
              </button>
            </div>
          </div>
        </div>
      )}

      {error && <div className="error">{error}</div>}

      {result && (
        <div className="result">
          <h3>Analysis Result</h3>
          <div className="result-content">
            <p><strong>Text:</strong> {result.text}</p>
            <p>
              <strong>Sentiment:</strong>
              <span style={{ color: getSentimentColor(result.sentiment) }}>
                {' '}{result.sentiment}
              </span>
            </p>
            <p><strong>Confidence:</strong> {(result.confidence * 100).toFixed(2)}%</p>
            <p><strong>Timestamp:</strong> {new Date(result.timestamp).toLocaleString()}</p>
          </div>
        </div>
      )}

      {batchResults.length > 0 && (
        <div className="batch-results">
          <h3>Batch Analysis Results</h3>
          <div className="results-list">
            {batchResults.map((result, index) => (
              <div key={index} className="result-item">
                <div className="result-header">
                  <strong>Text {index + 1}:</strong>
                  <span style={{ color: getSentimentColor(result.sentiment) }}>
                    {result.sentiment} ({(result.confidence * 100).toFixed(2)}%)
                  </span>
                </div>
                <p className="result-text">{result.text}</p>
                <p className="result-timestamp">
                  <strong>Timestamp:</strong> {new Date(result.timestamp).toLocaleString()}
                </p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default SentimentAnalyzer;