import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import App from './App';
import reportWebVitals from './reportWebVitals';
import { Toaster } from 'sonner';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <App />
    <Toaster
      position="top-right"
      toastOptions={{
        style: {
          background: '#111827',
          border: '1px solid #1e2d45',
          color: '#f1f5f9',
          fontFamily: "'DM Sans', sans-serif",
          fontSize: '14px',
        },
      }}
    />
  </React.StrictMode>
);

reportWebVitals();