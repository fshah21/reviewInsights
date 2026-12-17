import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [react()],
  // In development, anything under /api goes to your FastAPI server.
  server: { proxy: { "/api": "http://127.0.0.1:8000" } },
});
