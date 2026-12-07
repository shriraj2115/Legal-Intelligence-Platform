import { defineConfig } from "vite";

export default defineConfig({
  server: {
    host: "localhost",
    port: 5173,
    proxy: { "/api": process.env.LITIGATION_API_PROXY ?? "http://127.0.0.1:8000" },
  },
});
