import React, { useState } from 'react';
import { 
  Container, 
  Typography, 
  Box, 
  TextField, 
  Button, 
  Card, 
  CardContent,
  Grid,
  Paper,
  ThemeProvider,
  createTheme,
  CssBaseline,
  LinearProgress,
  Alert,
  Chip,
  Divider,
  IconButton,
  Tooltip,
  Fade,
  Slide
} from '@mui/material';
import { 
  LocationOn, 
  DirectionsBoat, 
  Schedule,
  AttachMoney,
  TrendingUp,
  Speed,
  Route,
  Info,
  Refresh,
  CheckCircle,
  Warning,
  Timeline
} from '@mui/icons-material';

// Create a custom theme
const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2',
      light: '#42a5f5',
      dark: '#1565c0',
    },
    secondary: {
      main: '#dc004e',
      light: '#ff5983',
      dark: '#9a0036',
    },
    background: {
      default: '#f5f7fa',
      paper: '#ffffff',
    },
  },
  typography: {
    fontFamily: '"Roboto", "Helvetica", "Arial", sans-serif',
    h3: {
      fontWeight: 700,
      background: 'linear-gradient(45deg, #1976d2, #42a5f5)',
      backgroundClip: 'text',
      WebkitBackgroundClip: 'text',
      WebkitTextFillColor: 'transparent',
    },
  },
  shape: {
    borderRadius: 12,
  },
  components: {
    MuiButton: {
      styleOverrides: {
        root: {
          textTransform: 'none',
          borderRadius: 8,
          fontWeight: 600,
          boxShadow: '0 4px 12px rgba(25, 118, 210, 0.3)',
          '&:hover': {
            boxShadow: '0 6px 20px rgba(25, 118, 210, 0.4)',
            transform: 'translateY(-2px)',
          },
          transition: 'all 0.3s ease',
        },
      },
    },
    MuiCard: {
      styleOverrides: {
        root: {
          borderRadius: 16,
          boxShadow: '0 8px 32px rgba(0,0,0,0.1)',
          border: '1px solid rgba(255,255,255,0.2)',
          backdropFilter: 'blur(10px)',
          transition: 'all 0.3s ease',
          '&:hover': {
            transform: 'translateY(-4px)',
            boxShadow: '0 12px 40px rgba(0,0,0,0.15)',
          },
        },
      },
    },
    MuiTextField: {
      styleOverrides: {
        root: {
          '& .MuiOutlinedInput-root': {
            borderRadius: 8,
            '&:hover fieldset': {
              borderColor: '#1976d2',
            },
          },
        },
      },
    },
  },
});

function App() {
  const [formData, setFormData] = useState({
    origin: '',
    destination: '',
    vesselType: '',
    cargoType: '',
    departureDate: ''
  });

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    
    try {
      const response = await fetch('/api/plan-voyage', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      });
      
      if (!response.ok) {
        throw new Error('Failed to plan voyage');
      }
      
      const data = await response.json();
      setResult(data);
    } catch (error) {
      console.error('Error:', error);
      setError('Failed to plan voyage. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleReset = () => {
    setFormData({
      origin: '',
      destination: '',
      vesselType: '',
      cargoType: '',
      departureDate: ''
    });
    setResult(null);
    setError(null);
  };

  const getRiskLevel = (weatherData) => {
    const avgWindSpeed = weatherData?.forecast?.reduce((sum, day) => sum + day.wind_speed, 0) / weatherData?.forecast?.length;
    if (avgWindSpeed > 25) return { level: 'High', color: 'error' };
    if (avgWindSpeed > 15) return { level: 'Medium', color: 'warning' };
    return { level: 'Low', color: 'success' };
  };

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Box
        sx={{
          minHeight: '100vh',
          background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
          py: 4,
        }}
      >
        <Container maxWidth="lg">
          <Fade in timeout={1000}>
            <Box sx={{ textAlign: 'center', mb: 6 }}>
              <Typography variant="h3" component="h1" gutterBottom>
                🚢 Automated Voyage Planner
              </Typography>
              <Typography variant="h6" component="h2" color="white" sx={{ opacity: 0.9 }}>
                AI-Powered Maritime Route Optimization & Cost Analysis
              </Typography>
              <Box sx={{ mt: 2 }}>
                <Chip 
                  icon={<TrendingUp />} 
                  label="Real-time Optimization" 
                  color="primary" 
                  variant="outlined"
                  sx={{ mr: 1, color: 'white', borderColor: 'white' }}
                />
                <Chip 
                  icon={<Speed />} 
                  label="Fast Processing" 
                  color="primary" 
                  variant="outlined"
                  sx={{ mr: 1, color: 'white', borderColor: 'white' }}
                />
                <Chip 
                  icon={<Route />} 
                  label="Smart Routing" 
                  color="primary" 
                  variant="outlined"
                  sx={{ color: 'white', borderColor: 'white' }}
                />
              </Box>
            </Box>
          </Fade>

          <Slide direction="up" in timeout={800}>
            <Paper 
              elevation={24} 
              sx={{ 
                p: 4, 
                borderRadius: 4,
                background: 'rgba(255, 255, 255, 0.95)',
                backdropFilter: 'blur(20px)',
                border: '1px solid rgba(255, 255, 255, 0.2)',
              }}
            >
              <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
                <Typography variant="h5" fontWeight={600} color="primary">
                  Voyage Planning Form
                </Typography>
                <Tooltip title="Reset Form">
                  <IconButton onClick={handleReset} color="primary">
                    <Refresh />
                  </IconButton>
                </Tooltip>
              </Box>

              {error && (
                <Alert severity="error" sx={{ mb: 3 }}>
                  {error}
                </Alert>
              )}

              <form onSubmit={handleSubmit}>
                <Grid container spacing={3}>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Origin Port"
                      name="origin"
                      value={formData.origin}
                      onChange={handleChange}
                      required
                      placeholder="e.g., Rotterdam, Netherlands"
                      InputProps={{
                        startAdornment: <LocationOn color="primary" sx={{ mr: 1 }} />,
                      }}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Destination Port"
                      name="destination"
                      value={formData.destination}
                      onChange={handleChange}
                      required
                      placeholder="e.g., Singapore"
                      InputProps={{
                        startAdornment: <LocationOn color="primary" sx={{ mr: 1 }} />,
                      }}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Vessel Type"
                      name="vesselType"
                      value={formData.vesselType}
                      onChange={handleChange}
                      required
                      placeholder="e.g., Container Ship, Tanker"
                      InputProps={{
                        startAdornment: <DirectionsBoat color="primary" sx={{ mr: 1 }} />,
                      }}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Cargo Type"
                      name="cargoType"
                      value={formData.cargoType}
                      onChange={handleChange}
                      required
                      placeholder="e.g., General Cargo, Oil, Chemicals"
                    />
                  </Grid>
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Departure Date"
                      name="departureDate"
                      type="date"
                      value={formData.departureDate}
                      onChange={handleChange}
                      required
                      InputLabelProps={{
                        shrink: true,
                      }}
                      InputProps={{
                        startAdornment: <Schedule color="primary" sx={{ mr: 1 }} />,
                      }}
                    />
                  </Grid>
                  <Grid item xs={12}>
                    <Button
                      type="submit"
                      variant="contained"
                      size="large"
                      fullWidth
                      disabled={loading}
                      sx={{ 
                        mt: 2, 
                        py: 1.5,
                        fontSize: '1.1rem',
                        background: 'linear-gradient(45deg, #1976d2, #42a5f5)',
                      }}
                    >
                      {loading ? (
                        <>
                          <LinearProgress sx={{ width: '100%', position: 'absolute', top: 0, left: 0 }} />
                          Planning Voyage...
                        </>
                      ) : (
                        '🚢 Plan Voyage'
                      )}
                    </Button>
                  </Grid>
                </Grid>
              </form>
            </Paper>
          </Slide>

          {result && (
            <Slide direction="up" in timeout={600}>
              <Box sx={{ mt: 6 }}>
                <Typography variant="h4" gutterBottom align="center" fontWeight={600} color="white">
                  🎯 Voyage Plan Results
                </Typography>
                
                <Grid container spacing={3}>
                  <Grid item xs={12} md={4}>
                    <Card>
                      <CardContent>
                        <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                          <Route color="primary" sx={{ mr: 1 }} />
                          <Typography variant="h6" fontWeight={600}>
                            Route Information
                          </Typography>
                        </Box>
                        <Divider sx={{ mb: 2 }} />
                        <Box sx={{ space: 2 }}>
                          <Typography variant="body1" sx={{ mb: 1 }}>
                            <strong>Distance:</strong> {result.voyage_plan?.route?.total_distance?.toLocaleString()} km
                          </Typography>
                          <Typography variant="body1" sx={{ mb: 1 }}>
                            <strong>Duration:</strong> {result.voyage_plan?.route?.estimated_duration} days
                          </Typography>
                          <Typography variant="body1">
                            <strong>Fuel:</strong> {result.voyage_plan?.route?.fuel_consumption} tons
                          </Typography>
                        </Box>
                      </CardContent>
                    </Card>
                  </Grid>

                  <Grid item xs={12} md={4}>
                    <Card>
                      <CardContent>
                        <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                          <AttachMoney color="primary" sx={{ mr: 1 }} />
                          <Typography variant="h6" fontWeight={600}>
                            Cost Analysis
                          </Typography>
                        </Box>
                        <Divider sx={{ mb: 2 }} />
                        <Box sx={{ space: 2 }}>
                          <Typography variant="body1" sx={{ mb: 1 }}>
                            <strong>Fuel:</strong> ${result.voyage_plan?.costs?.fuel?.toLocaleString()}
                          </Typography>
                          <Typography variant="body1" sx={{ mb: 1 }}>
                            <strong>Port Fees:</strong> ${result.voyage_plan?.costs?.port_fees?.toLocaleString()}
                          </Typography>
                          <Typography variant="h6" color="primary" fontWeight={600}>
                            Total: ${result.voyage_plan?.costs?.total?.toLocaleString()}
                          </Typography>
                        </Box>
                      </CardContent>
                    </Card>
                  </Grid>

                  <Grid item xs={12} md={4}>
                    <Card>
                      <CardContent>
                        <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                          <Timeline color="primary" sx={{ mr: 1 }} />
                          <Typography variant="h6" fontWeight={600}>
                            Weather & Risk
                          </Typography>
                        </Box>
                        <Divider sx={{ mb: 2 }} />
                        <Box sx={{ space: 2 }}>
                          <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                            {result.weather_data?.summary}
                          </Typography>
                          <Chip 
                            label={`Risk: ${getRiskLevel(result.weather_data).level}`}
                            color={getRiskLevel(result.weather_data).color}
                            size="small"
                          />
                        </Box>
                      </CardContent>
                    </Card>
                  </Grid>

                  <Grid item xs={12}>
                    <Card>
                      <CardContent>
                        <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                          <Info color="primary" sx={{ mr: 1 }} />
                          <Typography variant="h6" fontWeight={600}>
                            AI Insights & Recommendations
                          </Typography>
                        </Box>
                        <Divider sx={{ mb: 2 }} />
                        
                        <Typography variant="body1" color="primary" fontWeight={500} sx={{ mb: 2 }}>
                          {result.ai_insights?.optimization}
                        </Typography>
                        
                        <Box sx={{ mb: 2 }}>
                          <Typography variant="subtitle1" fontWeight={600} sx={{ mb: 1 }}>
                            💡 Key Recommendations:
                          </Typography>
                          <Grid container spacing={1}>
                            {result.ai_insights?.recommendations?.map((rec, index) => (
                              <Grid item xs={12} sm={6} key={index}>
                                <Box sx={{ display: 'flex', alignItems: 'flex-start', p: 1 }}>
                                  <CheckCircle color="success" sx={{ mr: 1, mt: 0.2, fontSize: '1rem' }} />
                                  <Typography variant="body2">{rec}</Typography>
                                </Box>
                              </Grid>
                            ))}
                          </Grid>
                        </Box>

                        <Box>
                          <Typography variant="subtitle1" fontWeight={600} sx={{ mb: 1 }}>
                            ⚠️ Risk Factors:
                          </Typography>
                          <Grid container spacing={1}>
                            {result.ai_insights?.risks?.map((risk, index) => (
                              <Grid item xs={12} sm={6} key={index}>
                                <Box sx={{ display: 'flex', alignItems: 'flex-start', p: 1 }}>
                                  <Warning color="warning" sx={{ mr: 1, mt: 0.2, fontSize: '1rem' }} />
                                  <Typography variant="body2">{risk}</Typography>
                                </Box>
                              </Grid>
                            ))}
                          </Grid>
                        </Box>
                      </CardContent>
                    </Card>
                  </Grid>
                </Grid>
              </Box>
            </Slide>
          )}
        </Container>
      </Box>
    </ThemeProvider>
  );
}

export default App; 