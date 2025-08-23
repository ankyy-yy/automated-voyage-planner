import React, { useState, useEffect, useRef } from 'react';
import { 
  Box, 
  Card, 
  CardContent, 
  Typography, 
  Grid, 
  FormControl, 
  InputLabel, 
  Select, 
  MenuItem, 
  Slider, 
  Chip, 
  Button,
  IconButton,
  Tooltip,
  Paper,
  Divider
} from '@mui/material';
import {
  Cloud as CloudIcon,
  Visibility as VisibilityIcon,
  Speed as SpeedIcon,
  Thermostat as ThermostatIcon,
  WaterDrop as WaterDropIcon,
  Refresh as RefreshIcon,
  Layers as LayersIcon,
  Fullscreen as FullscreenIcon,
  FullscreenExit as FullscreenExitIcon
} from '@mui/icons-material';
import { MapContainer, TileLayer, Marker, Popup, Circle, Polyline, useMap } from 'react-leaflet';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

// Fix for default markers in react-leaflet
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: require('leaflet/dist/images/marker-icon-2x.png'),
  iconUrl: require('leaflet/dist/images/marker-icon.png'),
  shadowUrl: require('leaflet/dist/images/marker-shadow.png'),
});

// Custom weather icons
const weatherIcons = {
  sunny: L.divIcon({
    className: 'custom-weather-icon',
    html: '☀️',
    iconSize: [30, 30],
    iconAnchor: [15, 15]
  }),
  cloudy: L.divIcon({
    className: 'custom-weather-icon',
    html: '☁️',
    iconSize: [30, 30],
    iconAnchor: [15, 15]
  }),
  rainy: L.divIcon({
    className: 'custom-weather-icon',
    html: '🌧️',
    iconSize: [30, 30],
    iconAnchor: [15, 15]
  }),
  stormy: L.divIcon({
    className: 'custom-weather-icon',
    html: '⛈️',
    iconSize: [30, 30],
    iconAnchor: [15, 15]
  }),
  foggy: L.divIcon({
    className: 'custom-weather-icon',
    html: '🌫️',
    iconSize: [30, 30],
    iconAnchor: [15, 15]
  })
};

// Map controls component
function MapControls({ onRefresh, onLayerChange, layers, activeLayer }) {
  return (
    <Box sx={{ position: 'absolute', top: 10, right: 10, zIndex: 1000 }}>
      <Paper elevation={3} sx={{ p: 1 }}>
        <Box display="flex" flexDirection="column" gap={1}>
          <Tooltip title="Refresh Weather Data">
            <IconButton size="small" onClick={onRefresh}>
              <RefreshIcon />
            </IconButton>
          </Tooltip>
          <Tooltip title="Layer Controls">
            <IconButton size="small">
              <LayersIcon />
            </IconButton>
          </Tooltip>
        </Box>
      </Paper>
    </Box>
  );
}

// Weather overlay component
function WeatherOverlay({ weatherData, routeData, selectedTime }) {
  const map = useMap();

  useEffect(() => {
    if (weatherData && weatherData.length > 0) {
      // Fit map to weather data bounds
      const bounds = L.latLngBounds(weatherData.map(point => [point.lat, point.lon]));
      map.fitBounds(bounds, { padding: [20, 20] });
    }
  }, [weatherData, map]);

  if (!weatherData) return null;

  return (
    <>
      {/* Weather markers */}
      {weatherData.map((point, index) => (
        <Marker
          key={index}
          position={[point.lat, point.lon]}
          icon={weatherIcons[point.condition] || weatherIcons.cloudy}
        >
          <Popup>
            <Box sx={{ minWidth: 200 }}>
              <Typography variant="h6" gutterBottom>
                {point.location}
              </Typography>
              <Grid container spacing={1}>
                <Grid item xs={6}>
                  <Typography variant="body2">
                    <ThermostatIcon sx={{ fontSize: 16, mr: 0.5 }} />
                    {point.temperature}°C
                  </Typography>
                </Grid>
                <Grid item xs={6}>
                  <Typography variant="body2">
                    <WaterDropIcon sx={{ fontSize: 16, mr: 0.5 }} />
                    {point.humidity}%
                  </Typography>
                </Grid>
                <Grid item xs={6}>
                  <Typography variant="body2">
                    <SpeedIcon sx={{ fontSize: 16, mr: 0.5 }} />
                    {point.windSpeed} knots
                  </Typography>
                </Grid>
                <Grid item xs={6}>
                  <Typography variant="body2">
                    <VisibilityIcon sx={{ fontSize: 16, mr: 0.5 }} />
                    {point.visibility} km
                  </Typography>
                </Grid>
              </Grid>
              <Divider sx={{ my: 1 }} />
              <Typography variant="body2" color="textSecondary">
                {point.description}
              </Typography>
            </Box>
          </Popup>
        </Marker>
      ))}

      {/* Route line */}
      {routeData && routeData.length > 1 && (
        <Polyline
          positions={routeData.map(point => [point.lat, point.lon])}
          color="#1976d2"
          weight={3}
          opacity={0.8}
        />
      )}

      {/* Weather risk areas */}
      {weatherData
        .filter(point => point.severity === 'high')
        .map((point, index) => (
          <Circle
            key={`risk-${index}`}
            center={[point.lat, point.lon]}
            radius={50000} // 50km radius
            pathOptions={{
              color: '#f44336',
              fillColor: '#f44336',
              fillOpacity: 0.2
            }}
          />
        ))}

      {/* Weather risk areas - medium */}
      {weatherData
        .filter(point => point.severity === 'medium')
        .map((point, index) => (
          <Circle
            key={`risk-medium-${index}`}
            center={[point.lat, point.lon]}
            radius={30000} // 30km radius
            pathOptions={{
              color: '#ff9800',
              fillColor: '#ff9800',
              fillOpacity: 0.15
            }}
          />
        ))}
    </>
  );
}

function WeatherMap({ routeData, weatherData, onWeatherUpdate }) {
  const [selectedTime, setSelectedTime] = useState(0);
  const [activeLayer, setActiveLayer] = useState('weather');
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [layers] = useState([
    { id: 'weather', name: 'Weather', icon: <CloudIcon /> },
    { id: 'wind', name: 'Wind', icon: <SpeedIcon /> },
    { id: 'precipitation', name: 'Precipitation', icon: <WaterDropIcon /> },
    { id: 'temperature', name: 'Temperature', icon: <ThermostatIcon /> }
  ]);

  const mapRef = useRef();

  // Sample weather data - in real app, this would come from API
  const sampleWeatherData = weatherData || [
    {
      lat: 40.7128,
      lon: -74.0060,
      location: 'New York',
      temperature: 22,
      humidity: 65,
      windSpeed: 15,
      visibility: 10,
      condition: 'sunny',
      severity: 'low',
      description: 'Clear skies with light winds'
    },
    {
      lat: 34.0522,
      lon: -118.2437,
      location: 'Los Angeles',
      temperature: 28,
      humidity: 45,
      windSpeed: 8,
      visibility: 15,
      condition: 'sunny',
      severity: 'low',
      description: 'Warm and clear conditions'
    },
    {
      lat: 25.7617,
      lon: -80.1918,
      location: 'Miami',
      temperature: 30,
      humidity: 80,
      windSpeed: 12,
      visibility: 8,
      condition: 'rainy',
      severity: 'medium',
      description: 'Humid with scattered showers'
    }
  ];

  const handleRefresh = () => {
    if (onWeatherUpdate) {
      onWeatherUpdate();
    }
  };

  const handleFullscreen = () => {
    setIsFullscreen(!isFullscreen);
  };

  const handleLayerChange = (layerId) => {
    setActiveLayer(layerId);
  };

  const getWeatherSummary = () => {
    const totalPoints = sampleWeatherData.length;
    const highRisk = sampleWeatherData.filter(p => p.severity === 'high').length;
    const mediumRisk = sampleWeatherData.filter(p => p.severity === 'medium').length;
    const lowRisk = sampleWeatherData.filter(p => p.severity === 'low').length;

    return { totalPoints, highRisk, mediumRisk, lowRisk };
  };

  const weatherSummary = getWeatherSummary();

  return (
    <Box sx={{ height: isFullscreen ? '100vh' : '600px', position: 'relative' }}>
      <Card sx={{ height: '100%' }}>
        <CardContent sx={{ height: '100%', p: 0, '&:last-child': { pb: 0 } }}>
          {/* Header */}
          <Box sx={{ p: 2, borderBottom: 1, borderColor: 'divider' }}>
            <Box display="flex" justifyContent="space-between" alignItems="center">
              <Typography variant="h6">
                Weather Map
              </Typography>
              <Box display="flex" gap={1}>
                <Tooltip title={isFullscreen ? 'Exit Fullscreen' : 'Fullscreen'}>
                  <IconButton size="small" onClick={handleFullscreen}>
                    {isFullscreen ? <FullscreenExitIcon /> : <FullscreenIcon />}
                  </IconButton>
                </Tooltip>
              </Box>
            </Box>
            
            {/* Weather Summary */}
            <Box display="flex" gap={2} sx={{ mt: 1 }}>
              <Chip
                icon={<CloudIcon />}
                label={`${weatherSummary.totalPoints} Weather Points`}
                size="small"
                variant="outlined"
              />
              <Chip
                icon={<SpeedIcon />}
                label={`${weatherSummary.highRisk} High Risk`}
                size="small"
                color="error"
                variant="outlined"
              />
              <Chip
                icon={<WaterDropIcon />}
                label={`${weatherSummary.mediumRisk} Medium Risk`}
                size="small"
                color="warning"
                variant="outlined"
              />
              <Chip
                icon={<ThermostatIcon />}
                label={`${weatherSummary.lowRisk} Low Risk`}
                size="small"
                color="success"
                variant="outlined"
              />
            </Box>
          </Box>

          {/* Map Container */}
          <Box sx={{ height: 'calc(100% - 120px)', position: 'relative' }}>
            <MapContainer
              ref={mapRef}
              center={[39.8283, -98.5795]}
              zoom={4}
              style={{ height: '100%', width: '100%' }}
            >
              <TileLayer
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
              />
              
              <WeatherOverlay
                weatherData={sampleWeatherData}
                routeData={routeData}
                selectedTime={selectedTime}
              />
            </MapContainer>

            {/* Map Controls */}
            <MapControls
              onRefresh={handleRefresh}
              onLayerChange={handleLayerChange}
              layers={layers}
              activeLayer={activeLayer}
            />

            {/* Time Slider */}
            <Box sx={{ position: 'absolute', bottom: 20, left: 20, right: 20, zIndex: 1000 }}>
              <Paper elevation={3} sx={{ p: 2 }}>
                <Typography variant="body2" gutterBottom>
                  Forecast Timeline
                </Typography>
                <Slider
                  value={selectedTime}
                  onChange={(event, newValue) => setSelectedTime(newValue)}
                  min={0}
                  max={168} // 7 days in hours
                  step={6} // 6-hour intervals
                  marks={[
                    { value: 0, label: 'Now' },
                    { value: 24, label: '24h' },
                    { value: 48, label: '48h' },
                    { value: 72, label: '72h' },
                    { value: 168, label: '7d' }
                  ]}
                  valueLabelDisplay="auto"
                  valueLabelFormat={(value) => `${Math.floor(value / 24)}d ${value % 24}h`}
                />
              </Paper>
            </Box>
          </Box>
        </CardContent>
      </Card>

      {/* Custom CSS for weather icons */}
      <style jsx>{`
        .custom-weather-icon {
          background: none !important;
          border: none !important;
        }
      `}</style>
    </Box>
  );
}

export default WeatherMap;
