import axios from "axios";
import { store } from "../redux/store.jsx"; 

// Create an Axios instance
const api = axios.create({
  baseURL: "http://localhost:8000", // change this to your backend URL
  headers: {
    "Content-Type": "application/json",
  },
});

// Optional: attach token automatically from Redux store
api.interceptors.request.use((config) => {
  const state = store.getState();
  const token = state.auth.token;
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});



export default api;
