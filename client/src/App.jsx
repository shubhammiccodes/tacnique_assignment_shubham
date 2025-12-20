import { BrowserRouter, Routes, Route } from "react-router-dom";
import AdminPage from "./pages/AdminPage";
import QuizPage from "./pages/QuizPage";
import PublicPage from "./pages/PublicPage";
import Navbar from "./components/Navbar";

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-50 text-gray-900">
        <Navbar />
        <div className="mt-4">
          <Routes>
            <Route path="/" element={<PublicPage />} />
            <Route path="/admin" element={<AdminPage />} />
            <Route path="/quiz/:id" element={<QuizPage />} />
          </Routes>
        </div>
      </div>
    </BrowserRouter>
  );
}

export default App;
