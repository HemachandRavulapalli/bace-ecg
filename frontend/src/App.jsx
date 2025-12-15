import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import Analyze from './pages/Analyze';
// import Results from './pages/Results'; // Merged into Analyze for smoother flow

import { ThemeProvider } from './context/ThemeContext';

function App() {
  return (
    <ThemeProvider>
      <Router>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/analyze" element={<Analyze />} />
          {/* Redirect sample route for direct access if needed */}
          <Route path="/sample" element={<Analyze />} />
        </Routes>
      </Router>
    </ThemeProvider>
  );
}

export default App;
