import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import "./index.css";
import Login from "./components/Login";
import AllPosts from "./components/AllPosts";
import Guest from "./components/Guest";
import ProtectedRoute from "./components/ProtectedRoute";

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Guest />} />

        <Route path="/login" element={<Login />} />

        <Route
          path="/user/post/all-myposts"
          element={
            <ProtectedRoute>
              <AllPosts />
            </ProtectedRoute>
          }
        />
      </Routes>
    </Router>
  );
}

export default App;
