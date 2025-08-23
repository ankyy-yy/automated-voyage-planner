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
  Chip, 
  Button,
  IconButton,
  Tooltip,
  Paper,
  Divider,
  List,
  ListItem,
  ListItemText,
  ListItemIcon
} from '@mui/material';
import {
  Route as RouteIcon,
  LocalShipping as VesselIcon,
  LocationOn as PortIcon,
  Speed as SpeedIcon,
  Timeline as TimelineIcon,
  Layers as LayersIcon,
  Fullscreen as FullscreenIcon,
  FullscreenExit as FullscreenExitIcon,
  Refresh as RefreshIcon,
  ZoomIn as ZoomInIcon,
  ZoomOut as ZoomOutIcon,
  MyLocation as MyLocationIcon,
  Info as InfoIcon,
  Warning as WarningIcon,
  CheckCircle as CheckIcon
} from '@mui/icons-material';
import { MapContainer, TileLayer, Marker, Popup, Circle, Polyline, useMap, ZoomControl } from 'react-leaflet';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

// Fix for default markers in react-leaflet
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: require('leaflet/dist/images/marker-icon-2x.png'),
  iconUrl: require('leaflet/dist/images/marker-icon.png'),
  shadowUrl: require('leaflet/dist/images/marker-shadow.png'),
});

// Custom vessel icon
const vesselIcon = L.divIcon({
  className: 'custom-vessel-icon',
  html: '🚢',
  iconSize: [40, 40],
  iconAnchor: [20, 20]
});

// Custom port icon
const portIcon = L.divIcon({
  className: 'custom-port-icon',
  html: '⚓',
  iconSize: [30, 30],
  iconAnchor: [15, 15]
});

// Custom waypoint icon
const waypointIcon = L.divIcon({
  className: 'custom-waypoint-icon',
  html: '📍',
  iconSize: [25, 25],
  iconAnchor: [12, 12]
});

// Map controls component
function MapControls({ onRefresh, onZoomIn, onZoomOut, onFitBounds }) {
  return (
    <Box sx={{ position: 'absolute', top: 10, right: 10, zIndex: 1000 }}>
      <Paper elevation={3} sx={{ p: 1 }}>
        <Box display="flex" flexDirection="column" gap={1}>
          <Tooltip title="Refresh Route Data">
            <IconButton size="small" onClick={onRefresh}>
              <RefreshIcon />
            </IconButton>
          </Tooltip>
          <Tooltip title="Zoom In">
            <IconButton size="small" onClick={onZoomIn}>
              <ZoomInIcon />
            </IconButton>
          </Tooltip>
          <Tooltip title="Zoom Out">
            <IconButton size="small" onClick={onZoomOut}>
              <ZoomOutIcon />
            </IconButton>
          </Tooltip>
          <Tooltip title="Fit to Route">
            <IconButton size="small" onClick={onFitBounds}>
              <MyLocationIcon />
            </IconButton>
          </Tooltip>
        </Box>
      </Paper>
    </Box>
  );
}

// Route overlay component
function RouteOverlay({ routeData, vesselData, portData, selectedRoute }) {
  const map = useMap();

  useEffect(() => {
    if (routeData && routeData.length > 0) {
      // Fit map to route bounds
      const bounds = L.latLngBounds(routeData.map(point => [point.lat, point.lon]));
      map.fitBounds(bounds, { padding: [20, 20] });
    }
  }, [routeData, map]);

  if (!routeData) return null;

  return (
    <>
      {/* Route line */}
      <Polyline
        positions={routeData.map(point => [point.lat, point.lon])}
        color="#1976d2"
        weight={4}
        opacity={0.8}
      />

      {/* Waypoints */}
      {routeData.map((point, index) => (
        <Marker
          key={`waypoint-${index}`}
          position={[point.lat, point.lon]}
          icon={waypointIcon}
        >
          <Popup>
            <Box sx={{ minWidth: 200 }}>
              <Typography variant="h6" gutterBottom>
                Waypoint {index + 1}
              </Typography>
              <List dense>
                <ListItem>
                  <ListItemIcon><LocationIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Coordinates" 
                    secondary={`${point.lat.toFixed(4)}, ${point.lon.toFixed(4)}`} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><TimelineIcon /></ListItemIcon>
                  <ListItemText 
                    primary="ETA" 
                    secondary={point.eta || 'N/A'} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><SpeedIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Speed" 
                    secondary={`${point.speed || 0} knots`} 
                  />
                </ListItem>
              </List>
            </Box>
          </Popup>
        </Marker>
      ))}

      {/* Port markers */}
      {portData && portData.map((port, index) => (
        <Marker
          key={`port-${index}`}
          position={[port.lat, port.lon]}
          icon={portIcon}
        >
          <Popup>
            <Box sx={{ minWidth: 250 }}>
              <Typography variant="h6" gutterBottom>
                {port.name}
              </Typography>
              <List dense>
                <ListItem>
                  <ListItemIcon><LocationIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Country" 
                    secondary={port.country} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><InfoIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Port Code" 
                    secondary={port.code} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><VesselIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Max Draft" 
                    secondary={`${port.maxDraft || 'N/A'} m`} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><TimelineIcon /></ListItemIcon>
                  <ListItemText 
                    primary="ETA" 
                    secondary={port.eta || 'N/A'} 
                  />
                </ListItem>
              </List>
            </Box>
          </Popup>
        </Marker>
      ))}

      {/* Vessel marker */}
      {vesselData && (
        <Marker
          position={[vesselData.lat, vesselData.lon]}
          icon={vesselIcon}
        >
          <Popup>
            <Box sx={{ minWidth: 250 }}>
              <Typography variant="h6" gutterBottom>
                {vesselData.name}
              </Typography>
              <List dense>
                <ListItem>
                  <ListItemIcon><VesselIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Vessel Type" 
                    secondary={vesselData.type} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><SpeedIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Current Speed" 
                    secondary={`${vesselData.speed} knots`} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><TimelineIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Course" 
                    secondary={`${vesselData.course}°`} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><InfoIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Status" 
                    secondary={vesselData.status} 
                  />
                </ListItem>
              </List>
            </Box>
          </Popup>
        </Marker>
      )}

      {/* Route segments with different colors based on conditions */}
      {routeData.length > 1 && routeData.map((point, index) => {
        if (index === 0) return null;
        
        const prevPoint = routeData[index - 1];
        const segmentColor = point.weatherRisk === 'high' ? '#f44336' : 
                           point.weatherRisk === 'medium' ? '#ff9800' : '#4caf50';
        
        return (
          <Polyline
            key={`segment-${index}`}
            positions={[[prevPoint.lat, prevPoint.lon], [point.lat, point.lon]]}
            color={segmentColor}
            weight={3}
            opacity={0.6}
          />
        );
      })}

      {/* Weather risk areas */}
      {routeData
        .filter(point => point.weatherRisk === 'high')
        .map((point, index) => (
          <Circle
            key={`risk-${index}`}
            center={[point.lat, point.lon]}
            radius={20000} // 20km radius
            pathOptions={{
              color: '#f44336',
              fillColor: '#f44336',
              fillOpacity: 0.1
            }}
          />
        ))}
    </>
  );
}

function RouteMap({ routeData, vesselData, portData, onRouteUpdate }) {
  const [selectedRoute, setSelectedRoute] = useState('optimized');
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [mapLayers, setMapLayers] = useState({
    route: true,
    ports: true,
    vessel: true,
    weather: false,
    traffic: false
  });

  const mapRef = useRef();

  // Sample route data - in real app, this would come from API
  const sampleRouteData = routeData || [
    { lat: 40.7128, lon: -74.0060, eta: '2024-01-15 08:00', speed: 12, weatherRisk: 'low' },
    { lat: 35.6762, lon: -75.5000, eta: '2024-01-16 14:00', speed: 14, weatherRisk: 'medium' },
    { lat: 30.2672, lon: -80.0000, eta: '2024-01-17 20:00', speed: 13, weatherRisk: 'low' },
    { lat: 25.7617, lon: -80.1918, eta: '2024-01-18 10:00', speed: 11, weatherRisk: 'high' }
  ];

  // Sample vessel data
  const sampleVesselData = vesselData || {
    name: 'MV Ocean Voyager',
    type: 'Bulk Carrier',
    lat: 37.7749,
    lon: -77.0000,
    speed: 13,
    course: 180,
    status: 'Underway'
  };

  // Sample port data
  const samplePortData = portData || [
    {
      name: 'Port of New York',
      code: 'USNYC',
      country: 'United States',
      lat: 40.7128,
      lon: -74.0060,
      maxDraft: 15.2,
      eta: '2024-01-15 08:00'
    },
    {
      name: 'Port of Miami',
      code: 'USMIA',
      country: 'United States',
      lat: 25.7617,
      lon: -80.1918,
      maxDraft: 12.8,
      eta: '2024-01-18 10:00'
    }
  ];

  const handleRefresh = () => {
    if (onRouteUpdate) {
      onRouteUpdate();
    }
  };

  const handleFullscreen = () => {
    setIsFullscreen(!isFullscreen);
  };

  const handleZoomIn = () => {
    if (mapRef.current) {
      mapRef.current.setZoom(mapRef.current.getZoom() + 1);
    }
  };

  const handleZoomOut = () => {
    if (mapRef.current) {
      mapRef.current.setZoom(mapRef.current.getZoom() - 1);
    }
  };

  const handleFitBounds = () => {
    if (mapRef.current && sampleRouteData.length > 0) {
      const bounds = L.latLngBounds(sampleRouteData.map(point => [point.lat, point.lon]));
      mapRef.current.fitBounds(bounds, { padding: [20, 20] });
    }
  };

  const getRouteSummary = () => {
    const totalDistance = sampleRouteData.length > 1 ? 
      sampleRouteData.reduce((acc, point, index) => {
        if (index === 0) return 0;
        const prevPoint = sampleRouteData[index - 1];
        const distance = Math.sqrt(
          Math.pow(point.lat - prevPoint.lat, 2) + 
          Math.pow(point.lon - prevPoint.lon, 2)
        ) * 111; // Rough conversion to km
        return acc + distance;
      }, 0) : 0;

    const highRiskSegments = sampleRouteData.filter(p => p.weatherRisk === 'high').length;
    const mediumRiskSegments = sampleRouteData.filter(p => p.weatherRisk === 'medium').length;
    const lowRiskSegments = sampleRouteData.filter(p => p.weatherRisk === 'low').length;

    return { totalDistance, highRiskSegments, mediumRiskSegments, lowRiskSegments };
  };

  const routeSummary = getRouteSummary();

  return (
    <Box sx={{ height: isFullscreen ? '100vh' : '600px', position: 'relative' }}>
      <Card sx={{ height: '100%' }}>
        <CardContent sx={{ height: '100%', p: 0, '&:last-child': { pb: 0 } }}>
          {/* Header */}
          <Box sx={{ p: 2, borderBottom: 1, borderColor: 'divider' }}>
            <Box display="flex" justifyContent="space-between" alignItems="center">
              <Typography variant="h6">
                Route Map
              </Typography>
              <Box display="flex" gap={1}>
                <Tooltip title={isFullscreen ? 'Exit Fullscreen' : 'Fullscreen'}>
                  <IconButton size="small" onClick={handleFullscreen}>
                    {isFullscreen ? <FullscreenExitIcon /> : <FullscreenIcon />}
                  </IconButton>
                </Tooltip>
              </Box>
            </Box>
            
            {/* Route Summary */}
            <Box display="flex" gap={2} sx={{ mt: 1 }}>
              <Chip
                icon={<RouteIcon />}
                label={`${routeSummary.totalDistance.toFixed(0)} km`}
                size="small"
                variant="outlined"
              />
              <Chip
                icon={<VesselIcon />}
                label={`${samplePortData.length} Ports`}
                size="small"
                variant="outlined"
              />
              <Chip
                icon={<WarningIcon />}
                label={`${routeSummary.highRiskSegments} High Risk`}
                size="small"
                color="error"
                variant="outlined"
              />
              <Chip
                icon={<InfoIcon />}
                label={`${routeSummary.mediumRiskSegments} Medium Risk`}
                size="small"
                color="warning"
                variant="outlined"
              />
              <Chip
                icon={<CheckIcon />}
                label={`${routeSummary.lowRiskSegments} Low Risk`}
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
              zoomControl={false}
            >
              <TileLayer
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
              />
              
              <RouteOverlay
                routeData={sampleRouteData}
                vesselData={sampleVesselData}
                portData={samplePortData}
                selectedRoute={selectedRoute}
              />

              <ZoomControl position="bottomright" />
            </MapContainer>

            {/* Map Controls */}
            <MapControls
              onRefresh={handleRefresh}
              onZoomIn={handleZoomIn}
              onZoomOut={handleZoomOut}
              onFitBounds={handleFitBounds}
            />

            {/* Layer Controls */}
            <Box sx={{ position: 'absolute', top: 10, left: 10, zIndex: 1000 }}>
              <Paper elevation={3} sx={{ p: 1 }}>
                <Typography variant="caption" display="block" gutterBottom>
                  Layers
                </Typography>
                <Box display="flex" flexDirection="column" gap={0.5}>
                  {Object.entries(mapLayers).map(([layer, visible]) => (
                    <Chip
                      key={layer}
                      label={layer.charAt(0).toUpperCase() + layer.slice(1)}
                      size="small"
                      variant={visible ? "filled" : "outlined"}
                      color={visible ? "primary" : "default"}
                      onClick={() => setMapLayers(prev => ({ ...prev, [layer]: !visible }))}
                      sx={{ fontSize: '0.7rem' }}
                    />
                  ))}
                </Box>
              </Paper>
            </Box>
          </Box>
        </CardContent>
      </Card>

      {/* Custom CSS for custom icons */}
      <style jsx>{`
        .custom-vessel-icon,
        .custom-port-icon,
        .custom-waypoint-icon {
          background: none !important;
          border: none !important;
        }
      `}</style>
    </Box>
  );
}

export default RouteMap;
