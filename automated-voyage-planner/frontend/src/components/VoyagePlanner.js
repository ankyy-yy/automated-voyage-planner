import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  TextField,
  Button,
  Grid,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  CircularProgress,
  Alert,
  Divider,
  Chip,
  Paper,
  Stepper,
  Step,
  StepLabel,
} from '@mui/material';
import {
  Route as RouteIcon,
  Cloud as WeatherIcon,
  LocalShipping as VesselIcon,
  Timeline as TimelineIcon,
  CheckCircle as CheckIcon,
} from '@mui/icons-material';
import { useMutation } from 'react-query';
import { toast } from 'react-hot-toast';
import { planVoyage } from '../services/api';
import VoyageResults from './VoyageResults';

const steps = ['Route Details', 'Vessel Information', 'Weather Analysis', 'Optimization'];

const vesselTypes = [
  { value: 'bulk_carrier', label: 'Bulk Carrier' },
  { value: 'container_ship', label: 'Container Ship' },
  { value: 'tanker', label: 'Tanker' },
  { value: 'lng_carrier', label: 'LNG Carrier' },
  { value: 'passenger_ship', label: 'Passenger Ship' },
  { value: 'general_cargo', label: 'General Cargo' },
];

const cargoTypes = [
  { value: 'dry_bulk', label: 'Dry Bulk' },
  { value: 'liquid_bulk', label: 'Liquid Bulk' },
  { value: 'containerized', label: 'Containerized' },
  { value: 'break_bulk', label: 'Break Bulk' },
  { value: 'lng', label: 'LNG' },
  { value: 'lpg', label: 'LPG' },
  { value: 'passengers', label: 'Passengers' },
];

function VoyagePlanner() {
  const [activeStep, setActiveStep] = useState(0);
  const [formData, setFormData] = useState({
    origin: '',
    destination: '',
    vessel_type: '',
    cargo_type: '',
    departure_date: '',
    vessel_speed: '',
    fuel_capacity: '',
    cargo_capacity: '',
  });

  const [results, setResults] = useState(null);

  const planVoyageMutation = useMutation(planVoyage, {
    onSuccess: (data) => {
      setResults(data);
      toast.success('Voyage plan generated successfully!');
    },
    onError: (error) => {
      toast.error('Failed to generate voyage plan. Please try again.');
      console.error('Voyage planning error:', error);
    },
  });

  const handleInputChange = (field, value) => {
    setFormData(prev => ({
      ...prev,
      [field]: value
    }));
  };

  const handleNext = () => {
    if (activeStep === steps.length - 1) {
      handleSubmit();
    } else {
      setActiveStep(prev => prev + 1);
    }
  };

  const handleBack = () => {
    setActiveStep(prev => prev - 1);
  };

  const handleSubmit = () => {
    // Validate required fields
    const requiredFields = ['origin', 'destination', 'vessel_type', 'cargo_type'];
    const missingFields = requiredFields.filter(field => !formData[field]);
    
    if (missingFields.length > 0) {
      toast.error(`Please fill in: ${missingFields.join(', ')}`);
      return;
    }

    planVoyageMutation.mutate(formData);
  };

  const isStepValid = (step) => {
    switch (step) {
      case 0:
        return formData.origin && formData.destination;
      case 1:
        return formData.vessel_type && formData.cargo_type;
      case 2:
        return true; // Weather analysis is automatic
      case 3:
        return true; // Optimization is automatic
      default:
        return false;
    }
  };

  const renderStepContent = (step) => {
    switch (step) {
      case 0:
        return (
          <Grid container spacing={3}>
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                label="Origin Port"
                value={formData.origin}
                onChange={(e) => handleInputChange('origin', e.target.value)}
                placeholder="e.g., ROT (Rotterdam)"
                helperText="Enter port code or coordinates (lat,lon)"
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                label="Destination Port"
                value={formData.destination}
                onChange={(e) => handleInputChange('destination', e.target.value)}
                placeholder="e.g., SIN (Singapore)"
                helperText="Enter port code or coordinates (lat,lon)"
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                label="Departure Date"
                type="date"
                value={formData.departure_date}
                onChange={(e) => handleInputChange('departure_date', e.target.value)}
                InputLabelProps={{ shrink: true }}
              />
            </Grid>
          </Grid>
        );

      case 1:
        return (
          <Grid container spacing={3}>
            <Grid item xs={12} md={6}>
              <FormControl fullWidth>
                <InputLabel>Vessel Type</InputLabel>
                <Select
                  value={formData.vessel_type}
                  label="Vessel Type"
                  onChange={(e) => handleInputChange('vessel_type', e.target.value)}
                >
                  {vesselTypes.map((type) => (
                    <MenuItem key={type.value} value={type.value}>
                      {type.label}
                    </MenuItem>
                  ))}
                </Select>
              </FormControl>
            </Grid>
            <Grid item xs={12} md={6}>
              <FormControl fullWidth>
                <InputLabel>Cargo Type</InputLabel>
                <Select
                  value={formData.cargo_type}
                  label="Cargo Type"
                  onChange={(e) => handleInputChange('cargo_type', e.target.value)}
                >
                  {cargoTypes.map((type) => (
                    <MenuItem key={type.value} value={type.value}>
                      {type.label}
                    </MenuItem>
                  ))}
                </Select>
              </FormControl>
            </Grid>
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                label="Vessel Speed (knots)"
                type="number"
                value={formData.vessel_speed}
                onChange={(e) => handleInputChange('vessel_speed', e.target.value)}
                placeholder="12"
                helperText="Average cruising speed"
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                label="Fuel Capacity (tons)"
                type="number"
                value={formData.fuel_capacity}
                onChange={(e) => handleInputChange('fuel_capacity', e.target.value)}
                placeholder="2000"
                helperText="Total fuel capacity"
              />
            </Grid>
          </Grid>
        );

      case 2:
        return (
          <Box textAlign="center" py={4}>
            <WeatherIcon sx={{ fontSize: 60, color: 'primary.main', mb: 2 }} />
            <Typography variant="h6" gutterBottom>
              Weather Analysis
            </Typography>
            <Typography variant="body2" color="text.secondary">
              Analyzing weather conditions along the route...
            </Typography>
            <CircularProgress sx={{ mt: 2 }} />
          </Box>
        );

      case 3:
        return (
          <Box textAlign="center" py={4}>
            <TimelineIcon sx={{ fontSize: 60, color: 'primary.main', mb: 2 }} />
            <Typography variant="h6" gutterBottom>
              Route Optimization
            </Typography>
            <Typography variant="body2" color="text.secondary">
              Optimizing route for efficiency and safety...
            </Typography>
            <CircularProgress sx={{ mt: 2 }} />
          </Box>
        );

      default:
        return null;
    }
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Voyage Planner
      </Typography>
      <Typography variant="body1" color="text.secondary" paragraph>
        Plan and optimize maritime voyages with AI-powered route planning and weather analysis.
      </Typography>

      <Grid container spacing={3}>
        {/* Form Section */}
        <Grid item xs={12} lg={6}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Voyage Details
              </Typography>
              
              {/* Stepper */}
              <Stepper activeStep={activeStep} sx={{ mb: 4 }}>
                {steps.map((label, index) => (
                  <Step key={label}>
                    <StepLabel>{label}</StepLabel>
                  </Step>
                ))}
              </Stepper>

              {/* Step Content */}
              {renderStepContent(activeStep)}

              {/* Navigation Buttons */}
              <Box sx={{ display: 'flex', justifyContent: 'space-between', mt: 4 }}>
                <Button
                  disabled={activeStep === 0}
                  onClick={handleBack}
                >
                  Back
                </Button>
                <Button
                  variant="contained"
                  onClick={handleNext}
                  disabled={!isStepValid(activeStep) || planVoyageMutation.isLoading}
                >
                  {activeStep === steps.length - 1 ? 'Generate Plan' : 'Next'}
                  {planVoyageMutation.isLoading && (
                    <CircularProgress size={20} sx={{ ml: 1 }} />
                  )}
                </Button>
              </Box>

              {/* Error Alert */}
              {planVoyageMutation.isError && (
                <Alert severity="error" sx={{ mt: 2 }}>
                  Failed to generate voyage plan. Please check your inputs and try again.
                </Alert>
              )}
            </CardContent>
          </Card>
        </Grid>

        {/* Results Section */}
        <Grid item xs={12} lg={6}>
          {results ? (
            <VoyageResults results={results} />
          ) : (
            <Card>
              <CardContent>
                <Box textAlign="center" py={4}>
                  <RouteIcon sx={{ fontSize: 60, color: 'text.secondary', mb: 2 }} />
                  <Typography variant="h6" gutterBottom>
                    Voyage Results
                  </Typography>
                  <Typography variant="body2" color="text.secondary">
                    Complete the form to generate your voyage plan
                  </Typography>
                </Box>
              </CardContent>
            </Card>
          )}
        </Grid>
      </Grid>

      {/* Quick Actions */}
      <Card sx={{ mt: 3 }}>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            Quick Actions
          </Typography>
          <Grid container spacing={2}>
            <Grid item>
              <Chip
                icon={<RouteIcon />}
                label="Popular Routes"
                clickable
                onClick={() => {
                  setFormData({
                    ...formData,
                    origin: 'ROT',
                    destination: 'SIN',
                    vessel_type: 'container_ship',
                    cargo_type: 'containerized',
                  });
                  setActiveStep(0);
                }}
              />
            </Grid>
            <Grid item>
              <Chip
                icon={<VesselIcon />}
                label="Bulk Carrier"
                clickable
                onClick={() => {
                  setFormData({
                    ...formData,
                    vessel_type: 'bulk_carrier',
                    cargo_type: 'dry_bulk',
                  });
                  setActiveStep(1);
                }}
              />
            </Grid>
            <Grid item>
              <Chip
                icon={<WeatherIcon />}
                label="Weather Check"
                clickable
                onClick={() => setActiveStep(2)}
              />
            </Grid>
          </Grid>
        </CardContent>
      </Card>
    </Box>
  );
}

export default VoyagePlanner; 