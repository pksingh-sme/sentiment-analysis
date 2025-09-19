import axios from 'axios';

// Get the API base URL from environment variables or use default
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    // You can add authentication tokens here if needed
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    console.error('API Error:', error.response || error.message);
    return Promise.reject(error);
  }
);

export interface SentimentRequest {
  text: string;
}

export interface SentimentResult {
  text: string;
  sentiment: string;
  confidence: number;
  timestamp: string;
}

export interface SentimentResponse {
  result: SentimentResult;
}

export interface BatchSentimentRequest {
  texts: string[];
}

export interface BatchSentimentResponse {
  results: SentimentResult[];
}

export interface ReportRequest {
  start_date?: string;
  end_date?: string;
}

export const sentimentService = {
  analyzeSentiment: (data: SentimentRequest) => {
    return api.post<SentimentResponse>('/sentiment/analyze', data);
  },
  
  analyzeBatch: (data: BatchSentimentRequest) => {
    return api.post<BatchSentimentResponse>('/sentiment/batch', data);
  },
};

export const reportService = {
  getReports: () => {
    return api.get('/reports');
  },
  
  generateReport: (data: ReportRequest) => {
    return api.post('/reports/generate', data);
  },
};

export const storageService = {
  uploadFile: (file: File) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post('/storage/upload-file', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },
  
  uploadData: (data: any) => {
    return api.post('/storage/upload-data', data);
  },
  
  listFiles: (extension?: string) => {
    const params = extension ? { extension } : {};
    return api.get('/storage/list-files', { params });
  },
  
  downloadFile: (filename: string) => {
    return api.get(`/storage/download/${filename}`);
  },
};

export default api;