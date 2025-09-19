import React, { useState, useEffect } from 'react';
import { Bar } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
);

const ReportDashboard: React.FC = () => {
  const [reportData, setReportData] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchReportData();
  }, []);

  const fetchReportData = async () => {
    setLoading(true);
    setError(null);
    
    try {
      // In a real app, this would fetch from your API
      // For now, we'll use mock data
      const mockData = {
        labels: ['Positive', 'Negative', 'Neutral'],
        datasets: [
          {
            label: 'Sentiment Distribution',
            data: [45, 25, 30],
            backgroundColor: [
              'rgba(76, 175, 80, 0.6)',   // Green for positive
              'rgba(244, 67, 54, 0.6)',   // Red for negative
              'rgba(255, 152, 0, 0.6)',   // Orange for neutral
            ],
            borderColor: [
              'rgba(76, 175, 80, 1)',
              'rgba(244, 67, 54, 1)',
              'rgba(255, 152, 0, 1)',
            ],
            borderWidth: 1,
          },
        ],
      };
      
      setReportData(mockData);
    } catch (err) {
      setError('Failed to fetch report data. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top' as const,
      },
      title: {
        display: true,
        text: 'Sentiment Analysis Report',
      },
    },
  };

  return (
    <div className="report-dashboard">
      <h2>Sentiment Analysis Reports</h2>
      
      {error && <div className="error">{error}</div>}
      
      {loading ? (
        <div>Loading report data...</div>
      ) : reportData ? (
        <div className="chart-container">
          <Bar options={chartOptions} data={reportData} />
        </div>
      ) : (
        <div>No report data available</div>
      )}
      
      <div className="report-actions">
        <button onClick={fetchReportData}>Refresh Data</button>
        <button>Export Report</button>
      </div>
    </div>
  );
};

export default ReportDashboard;