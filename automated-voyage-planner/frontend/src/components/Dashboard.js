import React, { useState, useEffect } from 'react';
import { 
  Box, 
  Card, 
  CardContent, 
  Typography, 
  Grid, 
  Button, 
  Chip, 
  List, 
  ListItem, 
  ListItemText, 
  ListItemIcon, 
  ListItemSecondaryAction,
  IconButton,
  Paper,
  Divider,
  LinearProgress,
  Avatar,
  Tooltip
} from '@mui/material';
import {
  Dashboard as DashboardIcon,
  Route as RouteIcon,
  Cloud as WeatherIcon,
  LocalShipping as VesselIcon,
  AttachMoney as MoneyIcon,
  Timeline as TimelineIcon,
  TrendingUp as TrendingUpIcon,
  TrendingDown as TrendingDownIcon,
  Warning as WarningIcon,
  CheckCircle as CheckIcon,
  Info as InfoIcon,
  Add as AddIcon,
  Visibility as VisibilityIcon,
  Edit as EditIcon,
  Delete as DeleteIcon,
  Refresh as RefreshIcon,
  CalendarToday as CalendarIcon,
  Speed as SpeedIcon,
  Fuel as FuelIcon,
  Schedule as ScheduleIcon,
  LocationOn as LocationIcon
} from '@mui/icons-material';
import { useQuery } from 'react-query';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip as RechartsTooltip, ResponsiveContainer, BarChart, Bar, PieChart, Pie, Cell } from 'recharts';
import { useNavigate } from 'react-router-dom';

// Sample data for charts
const fuelConsumptionData = [
  { month: 'Jan', consumption: 1200, cost: 480000 },
  { month: 'Feb', consumption: 1350, cost: 540000 },
  { month: 'Mar', consumption: 1100, cost: 440000 },
  { month: 'Apr', consumption: 1400, cost: 560000 },
  { month: 'May', consumption: 1250, cost: 500000 },
  { month: 'Jun', consumption: 1300, cost: 520000 }
];

const voyageStatsData = [
  { name: 'Completed', value: 45, color: '#4caf50' },
  { name: 'In Progress', value: 12, color: '#2196f3' },
  { name: 'Planned', value: 8, color: '#ff9800' },
  { name: 'Delayed', value: 3, color: '#f44336' }
];

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042'];

function Dashboard() {
  const navigate = useNavigate();
  const [recentVoyages, setRecentVoyages] = useState([
    {
      id: 1,
      name: 'NYC-LON-001',
      origin: 'New York',
      destination: 'London',
      status: 'completed',
      departure: '2024-01-10',
      arrival: '2024-01-18',
      distance: 3450,
      fuelConsumption: 1250,
      cost: 520000
    },
    {
      id: 2,
      name: 'ROT-SHA-002',
      origin: 'Rotterdam',
      destination: 'Shanghai',
      status: 'in_progress',
      departure: '2024-01-15',
      arrival: '2024-02-05',
      distance: 8900,
      fuelConsumption: 2100,
      cost: 840000
    },
    {
      id: 3,
      name: 'SIN-HAM-003',
      origin: 'Singapore',
      destination: 'Hamburg',
      status: 'planned',
      departure: '2024-01-25',
      arrival: '2024-02-20',
      distance: 7800,
      fuelConsumption: 1850,
      cost: 740000
    }
  ]);

  const [weatherAlerts, setWeatherAlerts] = useState([
    {
      id: 1,
      severity: 'high',
      location: 'North Atlantic',
      description: 'Storm warning - 40+ knot winds expected',
      timestamp: '2024-01-20 14:30'
    },
    {
      id: 2,
      severity: 'medium',
      location: 'Mediterranean Sea',
      description: 'Heavy fog conditions',
      timestamp: '2024-01-20 12:15'
    }
  ]);

  const getStatusColor = (status) => {
    switch (status) {
      case 'completed': return 'success';
      case 'in_progress': return 'primary';
      case 'planned': return 'warning';
      case 'delayed': return 'error';
      default: return 'default';
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'completed': return <CheckIcon />;
      case 'in_progress': return <TimelineIcon />;
      case 'planned': return <ScheduleIcon />;
      case 'delayed': return <WarningIcon />;
      default: return <InfoIcon />;
    }
  };

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 0,
      maximumFractionDigits: 0
    }).format(amount);
  };

  const formatDistance = (nauticalMiles) => {
    return `${nauticalMiles.toFixed(0)} NM`;
  };

  const handleNewVoyage = () => {
    navigate('/planner');
  };

  const handleViewVoyage = (voyageId) => {
    navigate(`/voyage/${voyageId}`);
  };

  const handleEditVoyage = (voyageId) => {
    navigate(`/planner?edit=${voyageId}`);
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Dashboard
      </Typography>

      {/* Key Metrics */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Total Voyages
                  </Typography>
                  <Typography variant="h4">
                    68
                  </Typography>
                  <Typography variant="body2" color="success.main">
                    <TrendingUpIcon sx={{ fontSize: 16, mr: 0.5 }} />
                    +12% this month
                  </Typography>
                </Box>
                <Avatar sx={{ bgcolor: 'primary.main' }}>
                  <RouteIcon />
                </Avatar>
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Active Voyages
                  </Typography>
                  <Typography variant="h4">
                    12
                  </Typography>
                  <Typography variant="body2" color="primary.main">
                    <TimelineIcon sx={{ fontSize: 16, mr: 0.5 }} />
                    Currently underway
                  </Typography>
                </Box>
                <Avatar sx={{ bgcolor: 'secondary.main' }}>
                  <VesselIcon />
                </Avatar>
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Fuel Consumption
                  </Typography>
                  <Typography variant="h4">
                    7,600 MT
                  </Typography>
                  <Typography variant="body2" color="warning.main">
                    <TrendingDownIcon sx={{ fontSize: 16, mr: 0.5 }} />
                    -5% vs last month
                  </Typography>
                </Box>
                <Avatar sx={{ bgcolor: 'warning.main' }}>
                  <FuelIcon />
                </Avatar>
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Total Costs
                  </Typography>
                  <Typography variant="h4">
                    $3.2M
                  </Typography>
                  <Typography variant="body2" color="error.main">
                    <TrendingUpIcon sx={{ fontSize: 16, mr: 0.5 }} />
                    +8% vs last month
                  </Typography>
                </Box>
                <Avatar sx={{ bgcolor: 'error.main' }}>
                  <MoneyIcon />
                </Avatar>
              </Box>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Charts and Analytics */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} md={8}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Fuel Consumption & Costs Trend
              </Typography>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={fuelConsumptionData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="month" />
                  <YAxis yAxisId="left" />
                  <YAxis yAxisId="right" orientation="right" />
                  <RechartsTooltip />
                  <Line yAxisId="left" type="monotone" dataKey="consumption" stroke="#8884d8" name="Consumption (MT)" />
                  <Line yAxisId="right" type="monotone" dataKey="cost" stroke="#82ca9d" name="Cost ($)" />
                </LineChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Voyage Status Distribution
              </Typography>
              <ResponsiveContainer width="100%" height={300}>
                <PieChart>
                  <Pie
                    data={voyageStatsData}
                    cx="50%"
                    cy="50%"
                    outerRadius={80}
                    dataKey="value"
                    label={({ name, value }) => `${name}: ${value}`}
                  >
                    {voyageStatsData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={entry.color} />
                    ))}
                  </Pie>
                  <RechartsTooltip />
                </PieChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Recent Voyages and Weather Alerts */}
      <Grid container spacing={3}>
        <Grid item xs={12} md={8}>
          <Card>
            <CardContent>
              <Box display="flex" justifyContent="space-between" alignItems="center" sx={{ mb: 2 }}>
                <Typography variant="h6">
                  Recent Voyages
                </Typography>
                <Button
                  variant="contained"
                  startIcon={<AddIcon />}
                  onClick={handleNewVoyage}
                  size="small"
                >
                  New Voyage
                </Button>
              </Box>
              
              <List>
                {recentVoyages.map((voyage, index) => (
                  <React.Fragment key={voyage.id}>
                    <ListItem>
                      <ListItemIcon>
                        <Avatar sx={{ bgcolor: `${getStatusColor(voyage.status)}.main` }}>
                          {getStatusIcon(voyage.status)}
                        </Avatar>
                      </ListItemIcon>
                      <ListItemText
                        primary={
                          <Box display="flex" alignItems="center" gap={1}>
                            <Typography variant="subtitle1">
                              {voyage.name}
                            </Typography>
                            <Chip
                              label={voyage.status.replace('_', ' ')}
                              color={getStatusColor(voyage.status)}
                              size="small"
                            />
                          </Box>
                        }
                        secondary={
                          <Box>
                            <Typography variant="body2" color="textSecondary">
                              {voyage.origin} → {voyage.destination}
                            </Typography>
                            <Box display="flex" gap={2} sx={{ mt: 0.5 }}>
                              <Typography variant="caption" color="textSecondary">
                                <LocationIcon sx={{ fontSize: 12, mr: 0.5 }} />
                                {formatDistance(voyage.distance)}
                              </Typography>
                              <Typography variant="caption" color="textSecondary">
                                <FuelIcon sx={{ fontSize: 12, mr: 0.5 }} />
                                {voyage.fuelConsumption} MT
                              </Typography>
                              <Typography variant="caption" color="textSecondary">
                                <MoneyIcon sx={{ fontSize: 12, mr: 0.5 }} />
                                {formatCurrency(voyage.cost)}
                              </Typography>
                            </Box>
                          </Box>
                        }
                      />
                      <ListItemSecondaryAction>
                        <Box display="flex" gap={1}>
                          <Tooltip title="View Details">
                            <IconButton size="small" onClick={() => handleViewVoyage(voyage.id)}>
                              <VisibilityIcon />
                            </IconButton>
                          </Tooltip>
                          <Tooltip title="Edit Voyage">
                            <IconButton size="small" onClick={() => handleEditVoyage(voyage.id)}>
                              <EditIcon />
                            </IconButton>
                          </Tooltip>
                        </Box>
                      </ListItemSecondaryAction>
                    </ListItem>
                    {index < recentVoyages.length - 1 && <Divider />}
                  </React.Fragment>
                ))}
              </List>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Box display="flex" justifyContent="space-between" alignItems="center" sx={{ mb: 2 }}>
                <Typography variant="h6">
                  Weather Alerts
                </Typography>
                <IconButton size="small">
                  <RefreshIcon />
                </IconButton>
              </Box>
              
              <List>
                {weatherAlerts.map((alert, index) => (
                  <React.Fragment key={alert.id}>
                    <ListItem>
                      <ListItemIcon>
                        <Avatar sx={{ bgcolor: `${alert.severity === 'high' ? 'error' : 'warning'}.main` }}>
                          <WarningIcon />
                        </Avatar>
                      </ListItemIcon>
                      <ListItemText
                        primary={alert.location}
                        secondary={
                          <Box>
                            <Typography variant="body2" color="textSecondary">
                              {alert.description}
                            </Typography>
                            <Typography variant="caption" color="textSecondary">
                              {new Date(alert.timestamp).toLocaleString()}
                            </Typography>
                          </Box>
                        }
                      />
                    </ListItem>
                    {index < weatherAlerts.length - 1 && <Divider />}
                  </React.Fragment>
                ))}
              </List>
              
              <Button
                variant="outlined"
                fullWidth
                startIcon={<WeatherIcon />}
                sx={{ mt: 2 }}
                onClick={() => navigate('/weather')}
              >
                View Weather Map
              </Button>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
}

export default Dashboard;
