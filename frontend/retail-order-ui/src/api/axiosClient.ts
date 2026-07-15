import axios from "axios";
import { appConfig } from "../config/appConfig"

export const axiosClient = axios.create({
  baseURL: appConfig.apiBaseUrl,
  headers: {
    "Content-Type": "application/json",
  },
});

// ---------------------------------------------
// REQUEST INTERCEPTOR
// (useful for auth tokens later)
// ---------------------------------------------
axiosClient.interceptors.request.use(
  (config) => {
    // Example for future JWT auth:
    // const token = localStorage.getItem("token");
    // if (token) {
    //   config.headers.Authorization = `Bearer ${token}`;
    // }

    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);


// ---------------------------------------------
// RESPONSE INTERCEPTOR (GLOBAL ERROR HANDLING)
// ---------------------------------------------
axiosClient.interceptors.response.use(
  (response) => response,
  (error) => {
    const status = error.response?.status;

    let message = "Something went wrong";

    // Network error (no response from server)
    if (!error.response) {
      message = "Network error. Please check your connection.";
      error.message = message;
      return Promise.reject(error);
    }

    // HTTP status handling
    switch (status) {
      case 400:
        message = "Bad request";
        break;

      case 401:
        message = "You are not authorized";
        break;

      case 403:
        message = "Access forbidden";
        break;

      case 404:
        message = "Resource not found";
        break;

      case 500:
        message = "Internal server error";
        break;

      default:
        message = `Request failed (${status})`;
        break;
    }

    // Attach readable message to error object
    error.message = message;

    return Promise.reject(error);
  }
);