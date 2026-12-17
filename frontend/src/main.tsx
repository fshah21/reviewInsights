import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Route, Routes } from "react-router-dom";
import ResultsPage from "./ResultsPage";
import UploadPage from "./UploadPage";
import "./styles.css";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<UploadPage />} />
        <Route path="/uploads/:id" element={<ResultsPage />} />
        <Route path="*" element={<UploadPage />} />
      </Routes>
    </BrowserRouter>
  </StrictMode>,
);
