// ============================================================
// src/App.js — Root component with client-side routing
// ============================================================

import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Home   from './pages/Home';
import Result from './pages/Result';

export default function App() {
  return (
    <Router>
      <Routes>
        {/* Page 1: Landing / Home */}
        <Route path="/" element={<Home />} />

        {/* Page 3: Dashboard / Results
            State is passed via router location.state */}
        <Route path="/result" element={<Result />} />
      </Routes>
    </Router>
  );
}
