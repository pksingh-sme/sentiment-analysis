import React, { useState } from 'react';
import './App.css';
import SentimentAnalyzer from './components/SentimentAnalyzer';
import ReportDashboard from './components/ReportDashboard';

function App() {
  const [activeTab, setActiveTab] = useState<'analyzer' | 'reports'>('analyzer');

  return (
    <div className="App">
      <header className="App-header">
        <h1>AI-Powered Sentiment Analyzer</h1>
        <nav>
          <button 
            className={activeTab === 'analyzer' ? 'active' : ''}
            onClick={() => setActiveTab('analyzer')}
          >
            Sentiment Analyzer
          </button>
          <button 
            className={activeTab === 'reports' ? 'active' : ''}
            onClick={() => setActiveTab('reports')}
          >
            Reports
          </button>
        </nav>
      </header>
      <main>
        {activeTab === 'analyzer' ? <SentimentAnalyzer /> : <ReportDashboard />}
      </main>
    </div>
  );
}

export default App;