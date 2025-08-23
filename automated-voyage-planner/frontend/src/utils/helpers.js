// Date and Time Utilities
export const formatDate = (date, format = 'YYYY-MM-DD') => {
  if (!date) return '';
  
  const d = new Date(date);
  if (isNaN(d.getTime())) return '';
  
  const year = d.getFullYear();
  const month = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  const hours = String(d.getHours()).padStart(2, '0');
  const minutes = String(d.getMinutes()).padStart(2, '0');
  const seconds = String(d.getSeconds()).padStart(2, '0');
  
  return format
    .replace('YYYY', year)
    .replace('MM', month)
    .replace('DD', day)
    .replace('HH', hours)
    .replace('mm', minutes)
    .replace('ss', seconds);
};

export const formatDateTime = (date) => {
  return formatDate(date, 'YYYY-MM-DD HH:mm');
};

export const formatRelativeTime = (date) => {
  if (!date) return '';
  
  const now = new Date();
  const past = new Date(date);
  const diffInSeconds = Math.floor((now - past) / 1000);
  
  if (diffInSeconds < 60) return 'Just now';
  if (diffInSeconds < 3600) return `${Math.floor(diffInSeconds / 60)}m ago`;
  if (diffInSeconds < 86400) return `${Math.floor(diffInSeconds / 3600)}h ago`;
  if (diffInSeconds < 2592000) return `${Math.floor(diffInSeconds / 86400)}d ago`;
  
  return formatDate(date, 'MMM DD, YYYY');
};

export const addDays = (date, days) => {
  const result = new Date(date);
  result.setDate(result.getDate() + days);
  return result;
};

export const addHours = (date, hours) => {
  const result = new Date(date);
  result.setHours(result.getHours() + hours);
  return result;
};

// Number and Currency Utilities
export const formatCurrency = (amount, currency = 'USD', locale = 'en-US') => {
  if (amount === null || amount === undefined) return '';
  
  return new Intl.NumberFormat(locale, {
    style: 'currency',
    currency: currency,
    minimumFractionDigits: 0,
    maximumFractionDigits: 2
  }).format(amount);
};

export const formatNumber = (number, decimals = 2) => {
  if (number === null || number === undefined) return '';
  
  return new Intl.NumberFormat('en-US', {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals
  }).format(number);
};

export const formatDistance = (nauticalMiles, unit = 'NM') => {
  if (nauticalMiles === null || nauticalMiles === undefined) return '';
  
  return `${formatNumber(nauticalMiles, 1)} ${unit}`;
};

export const formatSpeed = (knots) => {
  if (knots === null || knots === undefined) return '';
  
  return `${formatNumber(knots, 1)} knots`;
};

export const formatDuration = (hours) => {
  if (hours === null || hours === undefined) return '';
  
  const days = Math.floor(hours / 24);
  const remainingHours = hours % 24;
  
  if (days > 0) {
    return `${days}d ${remainingHours}h`;
  }
  return `${remainingHours}h`;
};

export const formatFuelConsumption = (metricTons) => {
  if (metricTons === null || metricTons === undefined) return '';
  
  return `${formatNumber(metricTons, 1)} MT`;
};

// String Utilities
export const capitalize = (str) => {
  if (!str) return '';
  return str.charAt(0).toUpperCase() + str.slice(1).toLowerCase();
};

export const titleCase = (str) => {
  if (!str) return '';
  return str.replace(/\w\S*/g, (txt) => 
    txt.charAt(0).toUpperCase() + txt.substr(1).toLowerCase()
  );
};

export const truncate = (str, length = 50) => {
  if (!str) return '';
  if (str.length <= length) return str;
  return str.substring(0, length) + '...';
};

export const slugify = (str) => {
  if (!str) return '';
  return str
    .toLowerCase()
    .replace(/[^\w\s-]/g, '')
    .replace(/[\s_-]+/g, '-')
    .replace(/^-+|-+$/g, '');
};

// Validation Utilities
export const isValidEmail = (email) => {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
};

export const isValidPhone = (phone) => {
  const phoneRegex = /^[\+]?[1-9][\d]{0,15}$/;
  return phoneRegex.test(phone.replace(/\s/g, ''));
};

export const isValidCoordinate = (lat, lon) => {
  return lat >= -90 && lat <= 90 && lon >= -180 && lon <= 180;
};

export const isValidPortCode = (code) => {
  return /^[A-Z]{2,5}$/.test(code);
};

export const isValidVesselIMO = (imo) => {
  return /^[0-9]{7}$/.test(imo);
};

// Color Utilities
export const getStatusColor = (status) => {
  const statusColors = {
    completed: '#4caf50',
    in_progress: '#2196f3',
    planned: '#ff9800',
    delayed: '#f44336',
    cancelled: '#9e9e9e',
    low: '#4caf50',
    medium: '#ff9800',
    high: '#f44336'
  };
  
  return statusColors[status] || '#9e9e9e';
};

export const getSeverityColor = (severity) => {
  const severityColors = {
    low: '#4caf50',
    medium: '#ff9800',
    high: '#f44336',
    critical: '#d32f2f'
  };
  
  return severityColors[severity] || '#9e9e9e';
};

// Array and Object Utilities
export const groupBy = (array, key) => {
  return array.reduce((groups, item) => {
    const group = item[key];
    groups[group] = groups[group] || [];
    groups[group].push(item);
    return groups;
  }, {});
};

export const sortBy = (array, key, direction = 'asc') => {
  return [...array].sort((a, b) => {
    let aVal = a[key];
    let bVal = b[key];
    
    if (typeof aVal === 'string') {
      aVal = aVal.toLowerCase();
      bVal = bVal.toLowerCase();
    }
    
    if (aVal < bVal) return direction === 'asc' ? -1 : 1;
    if (aVal > bVal) return direction === 'asc' ? 1 : -1;
    return 0;
  });
};

export const unique = (array, key = null) => {
  if (key) {
    const seen = new Set();
    return array.filter(item => {
      const value = item[key];
      if (seen.has(value)) {
        return false;
      }
      seen.add(value);
      return true;
    });
  }
  return [...new Set(array)];
};

export const chunk = (array, size) => {
  const chunks = [];
  for (let i = 0; i < array.length; i += size) {
    chunks.push(array.slice(i, i + size));
  }
  return chunks;
};

// Local Storage Utilities
export const setLocalStorage = (key, value) => {
  try {
    localStorage.setItem(key, JSON.stringify(value));
  } catch (error) {
    console.error('Error saving to localStorage:', error);
  }
};

export const getLocalStorage = (key, defaultValue = null) => {
  try {
    const item = localStorage.getItem(key);
    return item ? JSON.parse(item) : defaultValue;
  } catch (error) {
    console.error('Error reading from localStorage:', error);
    return defaultValue;
  }
};

export const removeLocalStorage = (key) => {
  try {
    localStorage.removeItem(key);
  } catch (error) {
    console.error('Error removing from localStorage:', error);
  }
};

// URL and Query Utilities
export const getQueryParam = (param) => {
  const urlParams = new URLSearchParams(window.location.search);
  return urlParams.get(param);
};

export const setQueryParam = (param, value) => {
  const url = new URL(window.location);
  url.searchParams.set(param, value);
  window.history.replaceState({}, '', url);
};

export const removeQueryParam = (param) => {
  const url = new URL(window.location);
  url.searchParams.delete(param);
  window.history.replaceState({}, '', url);
};

// File Utilities
export const formatFileSize = (bytes) => {
  if (bytes === 0) return '0 Bytes';
  
  const k = 1024;
  const sizes = ['Bytes', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
};

export const getFileExtension = (filename) => {
  return filename.slice((filename.lastIndexOf('.') - 1 >>> 0) + 2);
};

export const isValidFileType = (file, allowedTypes) => {
  return allowedTypes.includes(file.type);
};

export const isValidFileSize = (file, maxSizeMB) => {
  return file.size <= maxSizeMB * 1024 * 1024;
};

// Debounce and Throttle Utilities
export const debounce = (func, wait) => {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
};

export const throttle = (func, limit) => {
  let inThrottle;
  return function() {
    const args = arguments;
    const context = this;
    if (!inThrottle) {
      func.apply(context, args);
      inThrottle = true;
      setTimeout(() => inThrottle = false, limit);
    }
  };
};

// Error Handling Utilities
export const handleApiError = (error) => {
  if (error.response) {
    // Server responded with error status
    const { status, data } = error.response;
    switch (status) {
      case 400:
        return 'Invalid request. Please check your input.';
      case 401:
        return 'Unauthorized. Please log in again.';
      case 403:
        return 'Access denied. You don\'t have permission for this action.';
      case 404:
        return 'Resource not found.';
      case 422:
        return data.message || 'Validation error. Please check your input.';
      case 500:
        return 'Server error. Please try again later.';
      default:
        return data.message || 'An error occurred. Please try again.';
    }
  } else if (error.request) {
    // Network error
    return 'Network error. Please check your connection.';
  } else {
    // Other error
    return error.message || 'An unexpected error occurred.';
  }
};

// Maritime Specific Utilities
export const calculateDistance = (lat1, lon1, lat2, lon2) => {
  const R = 3440.065; // Earth's radius in nautical miles
  const dLat = (lat2 - lat1) * Math.PI / 180;
  const dLon = (lon2 - lon1) * Math.PI / 180;
  const a = 
    Math.sin(dLat/2) * Math.sin(dLat/2) +
    Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) * 
    Math.sin(dLon/2) * Math.sin(dLon/2);
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
  return R * c;
};

export const calculateETA = (distance, speed) => {
  if (!speed || speed <= 0) return null;
  const hours = distance / speed;
  return addHours(new Date(), hours);
};

export const calculateFuelConsumption = (distance, speed, consumptionRate) => {
  if (!speed || speed <= 0) return 0;
  const hours = distance / speed;
  return hours * consumptionRate;
};

export const getVesselTypeIcon = (vesselType) => {
  const vesselIcons = {
    'bulk_carrier': '🚢',
    'container_ship': '📦',
    'tanker': '⛽',
    'passenger_ship': '🛳️',
    'fishing_vessel': '🎣',
    'yacht': '⛵',
    'cargo_ship': '🚢'
  };
  
  return vesselIcons[vesselType] || '🚢';
};

export const getWeatherIcon = (condition) => {
  const weatherIcons = {
    'sunny': '☀️',
    'cloudy': '☁️',
    'rainy': '🌧️',
    'stormy': '⛈️',
    'foggy': '🌫️',
    'snowy': '❄️',
    'windy': '💨'
  };
  
  return weatherIcons[condition] || '🌤️';
};

// Export all utilities
export default {
  // Date and Time
  formatDate,
  formatDateTime,
  formatRelativeTime,
  addDays,
  addHours,
  
  // Number and Currency
  formatCurrency,
  formatNumber,
  formatDistance,
  formatSpeed,
  formatDuration,
  formatFuelConsumption,
  
  // String
  capitalize,
  titleCase,
  truncate,
  slugify,
  
  // Validation
  isValidEmail,
  isValidPhone,
  isValidCoordinate,
  isValidPortCode,
  isValidVesselIMO,
  
  // Color
  getStatusColor,
  getSeverityColor,
  
  // Array and Object
  groupBy,
  sortBy,
  unique,
  chunk,
  
  // Local Storage
  setLocalStorage,
  getLocalStorage,
  removeLocalStorage,
  
  // URL and Query
  getQueryParam,
  setQueryParam,
  removeQueryParam,
  
  // File
  formatFileSize,
  getFileExtension,
  isValidFileType,
  isValidFileSize,
  
  // Performance
  debounce,
  throttle,
  
  // Error Handling
  handleApiError,
  
  // Maritime
  calculateDistance,
  calculateETA,
  calculateFuelConsumption,
  getVesselTypeIcon,
  getWeatherIcon
};
