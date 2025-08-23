import React, { useState } from 'react';
import { 
  Box, 
  Card, 
  CardContent, 
  Typography, 
  Grid, 
  Chip, 
  Button, 
  Divider, 
  List, 
  ListItem, 
  ListItemText, 
  ListItemIcon,
  Accordion,
  AccordionSummary,
  AccordionDetails,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
  Tooltip
} from '@mui/material';
import {
  Route as RouteIcon,
  Timeline as TimelineIcon,
  AttachMoney as MoneyIcon,
  Cloud as WeatherIcon,
  Warning as WarningIcon,
  CheckCircle as CheckIcon,
  ExpandMore as ExpandMoreIcon,
  Download as DownloadIcon,
  Share as ShareIcon,
  Print as PrintIcon,
  LocalShipping as VesselIcon,
  Speed as SpeedIcon,
  Fuel as FuelIcon,
  Schedule as ScheduleIcon,
  LocationOn as LocationIcon
} from '@mui/icons-material';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip as RechartsTooltip, ResponsiveContainer, BarChart, Bar, PieChart, Pie, Cell } from 'recharts';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884D8'];

function VoyageResults({ results }) {
  const [expanded, setExpanded] = useState('panel1');

  const handleAccordionChange = (panel) => (event, isExpanded) => {
    setExpanded(isExpanded ? panel : false);
  };

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD'
    }).format(amount);
  };

  const formatDuration = (hours) => {
    const days = Math.floor(hours / 24);
    const remainingHours = hours % 24;
    return `${days}d ${remainingHours}h`;
  };

  const formatDistance = (nauticalMiles) => {
    return `${nauticalMiles.toFixed(1)} NM`;
  };

  const getWeatherSeverityColor = (severity) => {
    switch (severity.toLowerCase()) {
      case 'low': return 'success';
      case 'medium': return 'warning';
      case 'high': return 'error';
      default: return 'default';
    }
  };

  const handleDownload = () => {
    const dataStr = JSON.stringify(results, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'voyage-plan.json';
    link.click();
    URL.revokeObjectURL(url);
  };

  const handleShare = () => {
    if (navigator.share) {
      navigator.share({
        title: 'Voyage Plan',
        text: 'Check out this optimized voyage plan!',
        url: window.location.href
      });
    } else {
      navigator.clipboard.writeText(window.location.href);
      // You could add a toast notification here
    }
  };

  const handlePrint = () => {
    window.print();
  };

  if (!results) {
    return (
      <Card>
        <CardContent>
          <Typography variant="h6" color="textSecondary" align="center">
            Voyage results will appear here after planning
          </Typography>
        </CardContent>
      </Card>
    );
  }

  return (
    <Box>
      {/* Header with Actions */}
      <Card sx={{ mb: 2 }}>
        <CardContent>
          <Box display="flex" justifyContent="space-between" alignItems="center">
            <Typography variant="h5" gutterBottom>
              Voyage Plan Results
            </Typography>
            <Box>
              <Tooltip title="Download Plan">
                <IconButton onClick={handleDownload}>
                  <DownloadIcon />
                </IconButton>
              </Tooltip>
              <Tooltip title="Share Plan">
                <IconButton onClick={handleShare}>
                  <ShareIcon />
                </IconButton>
              </Tooltip>
              <Tooltip title="Print Plan">
                <IconButton onClick={handlePrint}>
                  <PrintIcon />
                </IconButton>
              </Tooltip>
            </Box>
          </Box>
          
          {/* Summary Cards */}
          <Grid container spacing={2} sx={{ mt: 2 }}>
            <Grid item xs={12} sm={6} md={3}>
              <Card variant="outlined">
                <CardContent>
                  <Box display="flex" alignItems="center">
                    <RouteIcon color="primary" sx={{ mr: 1 }} />
                    <Box>
                      <Typography variant="h6">
                        {formatDistance(results.totalDistance || 0)}
                      </Typography>
                      <Typography variant="body2" color="textSecondary">
                        Total Distance
                      </Typography>
                    </Box>
                  </Box>
                </CardContent>
              </Card>
            </Grid>
            
            <Grid item xs={12} sm={6} md={3}>
              <Card variant="outlined">
                <CardContent>
                  <Box display="flex" alignItems="center">
                    <ScheduleIcon color="primary" sx={{ mr: 1 }} />
                    <Box>
                      <Typography variant="h6">
                        {formatDuration(results.totalDuration || 0)}
                      </Typography>
                      <Typography variant="body2" color="textSecondary">
                        Duration
                      </Typography>
                    </Box>
                  </Box>
                </CardContent>
              </Card>
            </Grid>
            
            <Grid item xs={12} sm={6} md={3}>
              <Card variant="outlined">
                <CardContent>
                  <Box display="flex" alignItems="center">
                    <FuelIcon color="primary" sx={{ mr: 1 }} />
                    <Box>
                      <Typography variant="h6">
                        {results.fuelConsumption?.toFixed(1) || 0} MT
                      </Typography>
                      <Typography variant="body2" color="textSecondary">
                        Fuel Consumption
                      </Typography>
                    </Box>
                  </Box>
                </CardContent>
              </Card>
            </Grid>
            
            <Grid item xs={12} sm={6} md={3}>
              <Card variant="outlined">
                <CardContent>
                  <Box display="flex" alignItems="center">
                    <MoneyIcon color="primary" sx={{ mr: 1 }} />
                    <Box>
                      <Typography variant="h6">
                        {formatCurrency(results.totalCost || 0)}
                      </Typography>
                      <Typography variant="body2" color="textSecondary">
                        Total Cost
                      </Typography>
                    </Box>
                  </Box>
                </CardContent>
              </Card>
            </Grid>
          </Grid>
        </CardContent>
      </Card>

      {/* Detailed Results */}
      <Accordion expanded={expanded === 'panel1'} onChange={handleAccordionChange('panel1')}>
        <AccordionSummary expandIcon={<ExpandMoreIcon />}>
          <RouteIcon sx={{ mr: 1 }} />
          <Typography variant="h6">Route Details</Typography>
        </AccordionSummary>
        <AccordionDetails>
          <Grid container spacing={2}>
            <Grid item xs={12} md={6}>
              <Typography variant="subtitle1" gutterBottom>Route Information</Typography>
              <List dense>
                <ListItem>
                  <ListItemIcon><LocationIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Origin" 
                    secondary={results.origin || 'N/A'} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><LocationIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Destination" 
                    secondary={results.destination || 'N/A'} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><SpeedIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Average Speed" 
                    secondary={`${results.averageSpeed || 0} knots`} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemIcon><VesselIcon /></ListItemIcon>
                  <ListItemText 
                    primary="Vessel Type" 
                    secondary={results.vesselType || 'N/A'} 
                  />
                </ListItem>
              </List>
            </Grid>
            
            <Grid item xs={12} md={6}>
              <Typography variant="subtitle1" gutterBottom>Waypoints</Typography>
              <TableContainer component={Paper} variant="outlined">
                <Table size="small">
                  <TableHead>
                    <TableRow>
                      <TableCell>Point</TableCell>
                      <TableCell>Latitude</TableCell>
                      <TableCell>Longitude</TableCell>
                      <TableCell>ETA</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {(results.waypoints || []).map((waypoint, index) => (
                      <TableRow key={index}>
                        <TableCell>{waypoint.name || `WP${index + 1}`}</TableCell>
                        <TableCell>{waypoint.lat?.toFixed(4)}</TableCell>
                        <TableCell>{waypoint.lon?.toFixed(4)}</TableCell>
                        <TableCell>{waypoint.eta || 'N/A'}</TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
            </Grid>
          </Grid>
        </AccordionDetails>
      </Accordion>

      <Accordion expanded={expanded === 'panel2'} onChange={handleAccordionChange('panel2')}>
        <AccordionSummary expandIcon={<ExpandMoreIcon />}>
          <WeatherIcon sx={{ mr: 1 }} />
          <Typography variant="h6">Weather Analysis</Typography>
        </AccordionSummary>
        <AccordionDetails>
          <Grid container spacing={2}>
            <Grid item xs={12} md={6}>
              <Typography variant="subtitle1" gutterBottom>Weather Conditions</Typography>
              <List dense>
                {(results.weatherConditions || []).map((condition, index) => (
                  <ListItem key={index}>
                    <ListItemIcon>
                      <WeatherIcon color={getWeatherSeverityColor(condition.severity)} />
                    </ListItemIcon>
                    <ListItemText 
                      primary={condition.description} 
                      secondary={`${condition.location} - ${condition.severity} risk`} 
                    />
                  </ListItem>
                ))}
              </List>
            </Grid>
            
            <Grid item xs={12} md={6}>
              <Typography variant="subtitle1" gutterBottom>Weather Alerts</Typography>
              {(results.weatherAlerts || []).map((alert, index) => (
                <Chip
                  key={index}
                  icon={<WarningIcon />}
                  label={alert.message}
                  color={getWeatherSeverityColor(alert.severity)}
                  variant="outlined"
                  sx={{ m: 0.5 }}
                />
              ))}
            </Grid>
          </Grid>
        </AccordionDetails>
      </Accordion>

      <Accordion expanded={expanded === 'panel3'} onChange={handleAccordionChange('panel3')}>
        <AccordionSummary expandIcon={<ExpandMoreIcon />}>
          <MoneyIcon sx={{ mr: 1 }} />
          <Typography variant="h6">Cost Breakdown</Typography>
        </AccordionSummary>
        <AccordionDetails>
          <Grid container spacing={2}>
            <Grid item xs={12} md={6}>
              <Typography variant="subtitle1" gutterBottom>Cost Analysis</Typography>
              <List dense>
                <ListItem>
                  <ListItemText 
                    primary="Fuel Cost" 
                    secondary={formatCurrency(results.fuelCost || 0)} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemText 
                    primary="Port Fees" 
                    secondary={formatCurrency(results.portFees || 0)} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemText 
                    primary="Canal Fees" 
                    secondary={formatCurrency(results.canalFees || 0)} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemText 
                    primary="Other Costs" 
                    secondary={formatCurrency(results.otherCosts || 0)} 
                  />
                </ListItem>
                <Divider />
                <ListItem>
                  <ListItemText 
                    primary="Total Cost" 
                    secondary={formatCurrency(results.totalCost || 0)} 
                    primaryTypographyProps={{ fontWeight: 'bold' }}
                    secondaryTypographyProps={{ fontWeight: 'bold' }}
                  />
                </ListItem>
              </List>
            </Grid>
            
            <Grid item xs={12} md={6}>
              <Typography variant="subtitle1" gutterBottom>Cost Distribution</Typography>
              <ResponsiveContainer width="100%" height={200}>
                <PieChart>
                  <Pie
                    data={[
                      { name: 'Fuel', value: results.fuelCost || 0 },
                      { name: 'Port Fees', value: results.portFees || 0 },
                      { name: 'Canal Fees', value: results.canalFees || 0 },
                      { name: 'Other', value: results.otherCosts || 0 }
                    ]}
                    cx="50%"
                    cy="50%"
                    outerRadius={60}
                    dataKey="value"
                  >
                    {COLORS.map((color, index) => (
                      <Cell key={`cell-${index}`} fill={color} />
                    ))}
                  </Pie>
                  <RechartsTooltip formatter={(value) => formatCurrency(value)} />
                </PieChart>
              </ResponsiveContainer>
            </Grid>
          </Grid>
        </AccordionDetails>
      </Accordion>

      <Accordion expanded={expanded === 'panel4'} onChange={handleAccordionChange('panel4')}>
        <AccordionSummary expandIcon={<ExpandMoreIcon />}>
          <TimelineIcon sx={{ mr: 1 }} />
          <Typography variant="h6">Optimization Recommendations</Typography>
        </AccordionSummary>
        <AccordionDetails>
          <Grid container spacing={2}>
            <Grid item xs={12}>
              <Typography variant="subtitle1" gutterBottom>AI Recommendations</Typography>
              <List dense>
                {(results.recommendations || []).map((rec, index) => (
                  <ListItem key={index}>
                    <ListItemIcon>
                      <CheckIcon color="success" />
                    </ListItemIcon>
                    <ListItemText 
                      primary={rec.title} 
                      secondary={rec.description} 
                    />
                  </ListItem>
                ))}
              </List>
            </Grid>
            
            <Grid item xs={12}>
              <Typography variant="subtitle1" gutterBottom>Risk Assessment</Typography>
              <Grid container spacing={1}>
                {(results.risks || []).map((risk, index) => (
                  <Grid item key={index}>
                    <Chip
                      icon={<WarningIcon />}
                      label={risk.description}
                      color={getWeatherSeverityColor(risk.level)}
                      variant="outlined"
                    />
                  </Grid>
                ))}
              </Grid>
            </Grid>
          </Grid>
        </AccordionDetails>
      </Accordion>

      {/* Action Buttons */}
      <Box sx={{ mt: 3, display: 'flex', gap: 2, justifyContent: 'center' }}>
        <Button
          variant="contained"
          color="primary"
          startIcon={<RouteIcon />}
          onClick={() => {/* Handle view on map */}}
        >
          View on Map
        </Button>
        <Button
          variant="outlined"
          color="primary"
          startIcon={<TimelineIcon />}
          onClick={() => {/* Handle detailed analysis */}}
        >
          Detailed Analysis
        </Button>
        <Button
          variant="outlined"
          color="secondary"
          startIcon={<ShareIcon />}
          onClick={handleShare}
        >
          Share Plan
        </Button>
      </Box>
    </Box>
  );
}

export default VoyageResults;
