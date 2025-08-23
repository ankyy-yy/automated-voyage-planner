import axios from 'axios';

// Create axios instance with base configuration
const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || 'http://localhost:5000/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for adding auth tokens
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for handling errors
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    if (error.response?.status === 401) {
      // Handle unauthorized access
      localStorage.removeItem('authToken');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Health check
export const healthCheck = () => {
  return api.get('/health');
};

// Voyage Planning
export const planVoyage = async (voyageData) => {
  try {
    const response = await api.post('/plan-voyage', voyageData);
    return response;
  } catch (error) {
    console.error('Error planning voyage:', error);
    throw error;
  }
};

export const getVoyageHistory = async (params = {}) => {
  try {
    const response = await api.get('/voyages', { params });
    return response;
  } catch (error) {
    console.error('Error fetching voyage history:', error);
    throw error;
  }
};

export const getVoyageDetails = async (voyageId) => {
  try {
    const response = await api.get(`/voyages/${voyageId}`);
    return response;
  } catch (error) {
    console.error('Error fetching voyage details:', error);
    throw error;
  }
};

export const updateVoyage = async (voyageId, voyageData) => {
  try {
    const response = await api.put(`/voyages/${voyageId}`, voyageData);
    return response;
  } catch (error) {
    console.error('Error updating voyage:', error);
    throw error;
  }
};

export const deleteVoyage = async (voyageId) => {
  try {
    const response = await api.delete(`/voyages/${voyageId}`);
    return response;
  } catch (error) {
    console.error('Error deleting voyage:', error);
    throw error;
  }
};

// Weather Services
export const getWeatherForecast = async (params) => {
  try {
    const response = await api.get('/weather/forecast', { params });
    return response;
  } catch (error) {
    console.error('Error fetching weather forecast:', error);
    throw error;
  }
};

export const getCurrentWeather = async (lat, lon) => {
  try {
    const response = await api.get('/weather/current', { 
      params: { lat, lon } 
    });
    return response;
  } catch (error) {
    console.error('Error fetching current weather:', error);
    throw error;
  }
};

export const getWeatherAlerts = async (region) => {
  try {
    const response = await api.get('/weather/alerts', { 
      params: { region } 
    });
    return response;
  } catch (error) {
    console.error('Error fetching weather alerts:', error);
    throw error;
  }
};

export const getMarineWeather = async (params) => {
  try {
    const response = await api.get('/weather/marine', { params });
    return response;
  } catch (error) {
    console.error('Error fetching marine weather:', error);
    throw error;
  }
};

// Bunker Services
export const getBunkerPrices = async (portCode = null) => {
  try {
    const response = await api.get('/bunker/prices', { 
      params: { port_code: portCode } 
    });
    return response;
  } catch (error) {
    console.error('Error fetching bunker prices:', error);
    throw error;
  }
};

export const getBunkerTrends = async (params = {}) => {
  try {
    const response = await api.get('/bunker/trends', { params });
    return response;
  } catch (error) {
    console.error('Error fetching bunker trends:', error);
    throw error;
  }
};

export const optimizeBunkering = async (voyagePlan, vesselCapacity) => {
  try {
    const response = await api.post('/bunker/optimize', {
      voyage_plan: voyagePlan,
      vessel_capacity: vesselCapacity
    });
    return response;
  } catch (error) {
    console.error('Error optimizing bunkering:', error);
    throw error;
  }
};

// Port Services
export const getPortInfo = async (portCode) => {
  try {
    const response = await api.get(`/ports/${portCode}`);
    return response;
  } catch (error) {
    console.error('Error fetching port info:', error);
    throw error;
  }
};

export const searchPorts = async (query) => {
  try {
    const response = await api.get('/ports/search', { 
      params: { q: query } 
    });
    return response;
  } catch (error) {
    console.error('Error searching ports:', error);
    throw error;
  }
};

export const getNearbyPorts = async (lat, lon, radius = 100) => {
  try {
    const response = await api.get('/ports/nearby', { 
      params: { lat, lon, radius } 
    });
    return response;
  } catch (error) {
    console.error('Error fetching nearby ports:', error);
    throw error;
  }
};

export const getPortFees = async (portCode) => {
  try {
    const response = await api.get(`/ports/${portCode}/fees`);
    return response;
  } catch (error) {
    console.error('Error fetching port fees:', error);
    throw error;
  }
};

// AI Chat Services
export const sendChatMessage = async (messageData) => {
  try {
    const response = await api.post('/ai/chat', messageData);
    return response;
  } catch (error) {
    console.error('Error sending chat message:', error);
    throw error;
  }
};

export const analyzeVoyage = async (voyageData) => {
  try {
    const response = await api.post('/ai/analyze-voyage', voyageData);
    return response;
  } catch (error) {
    console.error('Error analyzing voyage:', error);
    throw error;
  }
};

// Route Optimization
export const optimizeRoute = async (routeData) => {
  try {
    const response = await api.post('/routes/optimize', routeData);
    return response;
  } catch (error) {
    console.error('Error optimizing route:', error);
    throw error;
  }
};

export const getRouteAlternatives = async (origin, destination, criteria = 'balanced') => {
  try {
    const response = await api.get('/routes/alternatives', {
      params: { origin, destination, criteria }
    });
    return response;
  } catch (error) {
    console.error('Error fetching route alternatives:', error);
    throw error;
  }
};

// Analytics and Reports
export const getVoyageAnalytics = async (params = {}) => {
  try {
    const response = await api.get('/analytics/voyages', { params });
    return response;
  } catch (error) {
    console.error('Error fetching voyage analytics:', error);
    throw error;
  }
};

export const getFuelAnalytics = async (params = {}) => {
  try {
    const response = await api.get('/analytics/fuel', { params });
    return response;
  } catch (error) {
    console.error('Error fetching fuel analytics:', error);
    throw error;
  }
};

export const getCostAnalytics = async (params = {}) => {
  try {
    const response = await api.get('/analytics/costs', { params });
    return response;
  } catch (error) {
    console.error('Error fetching cost analytics:', error);
    throw error;
  }
};

export const generateReport = async (reportType, params = {}) => {
  try {
    const response = await api.post('/reports/generate', {
      type: reportType,
      params: params
    });
    return response;
  } catch (error) {
    console.error('Error generating report:', error);
    throw error;
  }
};

// User Management (if needed)
export const login = async (credentials) => {
  try {
    const response = await api.post('/auth/login', credentials);
    if (response.token) {
      localStorage.setItem('authToken', response.token);
    }
    return response;
  } catch (error) {
    console.error('Error logging in:', error);
    throw error;
  }
};

export const logout = () => {
  localStorage.removeItem('authToken');
};

export const getProfile = async () => {
  try {
    const response = await api.get('/auth/profile');
    return response;
  } catch (error) {
    console.error('Error fetching profile:', error);
    throw error;
  }
};

// File Upload
export const uploadFile = async (file, type) => {
  try {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('type', type);

    const response = await api.post('/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response;
  } catch (error) {
    console.error('Error uploading file:', error);
    throw error;
  }
};

// Export API instance for direct use if needed
export default api;
