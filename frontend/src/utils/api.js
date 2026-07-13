import axios from "axios";

const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || "https://tamil-learning-assistant.onrender.com",
  timeout: 300000,  // 5 min timeout for LLM responses
});

// Response interceptor for auth errors
api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      localStorage.removeItem("token");
      window.location.href = "/login";
    }
    return Promise.reject(err);
  }
);

export default api;
