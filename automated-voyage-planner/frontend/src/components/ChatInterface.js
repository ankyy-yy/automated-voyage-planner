import React, { useState, useRef, useEffect } from 'react';
import { 
  Box, 
  Card, 
  CardContent, 
  Typography, 
  TextField, 
  Button, 
  IconButton, 
  List, 
  ListItem, 
  ListItemText, 
  ListItemAvatar, 
  Avatar, 
  Paper, 
  Divider, 
  Chip, 
  Tooltip,
  CircularProgress,
  Alert,
  Accordion,
  AccordionSummary,
  AccordionDetails
} from '@mui/material';
import {
  Send as SendIcon,
  Chat as ChatIcon,
  Person as PersonIcon,
  SmartToy as BotIcon,
  Clear as ClearIcon,
  ExpandMore as ExpandMoreIcon,
  Route as RouteIcon,
  Cloud as WeatherIcon,
  LocalShipping as VesselIcon,
  AttachMoney as MoneyIcon,
  Info as InfoIcon,
  Warning as WarningIcon,
  CheckCircle as CheckIcon
} from '@mui/icons-material';
import { useMutation } from 'react-query';
import { toast } from 'react-hot-toast';
import { sendChatMessage } from '../services/api';

// Quick action suggestions
const quickActions = [
  {
    label: 'Plan a voyage',
    icon: <RouteIcon />,
    message: 'Help me plan a voyage from New York to London'
  },
  {
    label: 'Weather forecast',
    icon: <WeatherIcon />,
    message: 'What\'s the weather forecast for the North Atlantic?'
  },
  {
    label: 'Vessel optimization',
    icon: <VesselIcon />,
    message: 'How can I optimize my vessel\'s fuel consumption?'
  },
  {
    label: 'Cost analysis',
    icon: <MoneyIcon />,
    message: 'What are the typical costs for a transatlantic voyage?'
  },
  {
    label: 'Port information',
    icon: <InfoIcon />,
    message: 'Tell me about the Port of Rotterdam'
  },
  {
    label: 'Safety tips',
    icon: <WarningIcon />,
    message: 'What safety considerations should I have for winter navigation?'
  }
];

// Message component
function Message({ message, isUser }) {
  const [expanded, setExpanded] = useState(false);

  const formatMessage = (text) => {
    // Simple markdown-like formatting
    return text
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/`(.*?)`/g, '<code>$1</code>')
      .replace(/\n/g, '<br />');
  };

  const extractSuggestions = (text) => {
    // Extract suggestions from AI responses (marked with [SUGGESTION: ...])
    const suggestions = [];
    const suggestionRegex = /\[SUGGESTION: (.*?)\]/g;
    let match;
    
    while ((match = suggestionRegex.exec(text)) !== null) {
      suggestions.push(match[1]);
    }
    
    return suggestions;
  };

  const suggestions = extractSuggestions(message.text);
  const displayText = message.text.replace(/\[SUGGESTION: .*?\]/g, '');

  return (
    <ListItem
      sx={{
        flexDirection: 'column',
        alignItems: isUser ? 'flex-end' : 'flex-start',
        mb: 2
      }}
    >
      <Box
        sx={{
          display: 'flex',
          alignItems: 'flex-start',
          maxWidth: '80%',
          flexDirection: isUser ? 'row-reverse' : 'row'
        }}
      >
        <Avatar
          sx={{
            bgcolor: isUser ? 'primary.main' : 'secondary.main',
            mr: isUser ? 0 : 1,
            ml: isUser ? 1 : 0,
            width: 32,
            height: 32
          }}
        >
          {isUser ? <PersonIcon /> : <BotIcon />}
        </Avatar>
        
        <Paper
          elevation={1}
          sx={{
            p: 2,
            bgcolor: isUser ? 'primary.light' : 'grey.50',
            color: isUser ? 'white' : 'text.primary',
            borderRadius: 2,
            maxWidth: '100%'
          }}
        >
          <Typography
            variant="body2"
            dangerouslySetInnerHTML={{ __html: formatMessage(displayText) }}
            sx={{ 
              whiteSpace: 'pre-wrap',
              '& strong': { fontWeight: 'bold' },
              '& em': { fontStyle: 'italic' },
              '& code': { 
                bgcolor: 'rgba(0,0,0,0.1)', 
                px: 0.5, 
                borderRadius: 0.5,
                fontFamily: 'monospace'
              }
            }}
          />
          
          {suggestions.length > 0 && (
            <Box sx={{ mt: 2 }}>
              <Typography variant="caption" color="textSecondary" display="block" gutterBottom>
                Suggestions:
              </Typography>
              <Box display="flex" flexWrap="wrap" gap={1}>
                {suggestions.map((suggestion, index) => (
                  <Chip
                    key={index}
                    label={suggestion}
                    size="small"
                    variant="outlined"
                    clickable
                    sx={{ fontSize: '0.7rem' }}
                  />
                ))}
              </Box>
            </Box>
          )}
          
          {message.timestamp && (
            <Typography
              variant="caption"
              color={isUser ? 'rgba(255,255,255,0.7)' : 'textSecondary'}
              sx={{ display: 'block', mt: 1 }}
            >
              {new Date(message.timestamp).toLocaleTimeString()}
            </Typography>
          )}
        </Paper>
      </Box>
    </ListItem>
  );
}

function ChatInterface() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      text: "Hello! I'm your AI maritime assistant. I can help you with voyage planning, weather analysis, vessel optimization, and more. How can I assist you today?",
      isUser: false,
      timestamp: new Date()
    }
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const messagesEndRef = useRef(null);

  const chatMutation = useMutation(sendChatMessage, {
    onSuccess: (data) => {
      const newMessage = {
        id: Date.now(),
        text: data.response || 'I apologize, but I couldn\'t process your request. Please try again.',
        isUser: false,
        timestamp: new Date()
      };
      setMessages(prev => [...prev, newMessage]);
      setIsTyping(false);
    },
    onError: (error) => {
      const errorMessage = {
        id: Date.now(),
        text: 'Sorry, I encountered an error while processing your request. Please try again.',
        isUser: false,
        timestamp: new Date()
      };
      setMessages(prev => [...prev, errorMessage]);
      setIsTyping(false);
      toast.error('Failed to send message');
    }
  });

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async () => {
    if (!inputValue.trim()) return;

    const userMessage = {
      id: Date.now(),
      text: inputValue,
      isUser: true,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsTyping(true);

    try {
      await chatMutation.mutateAsync({ message: inputValue });
    } catch (error) {
      console.error('Chat error:', error);
    }
  };

  const handleQuickAction = (action) => {
    setInputValue(action.message);
  };

  const handleClearChat = () => {
    setMessages([
      {
        id: Date.now(),
        text: "Hello! I'm your AI maritime assistant. I can help you with voyage planning, weather analysis, vessel optimization, and more. How can I assist you today?",
        isUser: false,
        timestamp: new Date()
      }
    ]);
  };

  const handleKeyPress = (event) => {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      handleSendMessage();
    }
  };

  return (
    <Box sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
      <Card sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
        <CardContent sx={{ flex: 1, display: 'flex', flexDirection: 'column', p: 0 }}>
          {/* Header */}
          <Box sx={{ p: 2, borderBottom: 1, borderColor: 'divider' }}>
            <Box display="flex" justifyContent="space-between" alignItems="center">
              <Box display="flex" alignItems="center" gap={1}>
                <ChatIcon color="primary" />
                <Typography variant="h6">
                  AI Maritime Assistant
                </Typography>
              </Box>
              <Tooltip title="Clear Chat">
                <IconButton size="small" onClick={handleClearChat}>
                  <ClearIcon />
                </IconButton>
              </Tooltip>
            </Box>
          </Box>

          {/* Messages Area */}
          <Box sx={{ flex: 1, overflow: 'auto', p: 2 }}>
            <List sx={{ p: 0 }}>
              {messages.map((message) => (
                <Message key={message.id} message={message} isUser={message.isUser} />
              ))}
              
              {isTyping && (
                <ListItem sx={{ justifyContent: 'flex-start' }}>
                  <Box display="flex" alignItems="center" gap={1}>
                    <Avatar sx={{ bgcolor: 'secondary.main', width: 32, height: 32 }}>
                      <BotIcon />
                    </Avatar>
                    <Paper elevation={1} sx={{ p: 2, bgcolor: 'grey.50', borderRadius: 2 }}>
                      <Box display="flex" alignItems="center" gap={1}>
                        <CircularProgress size={16} />
                        <Typography variant="body2" color="textSecondary">
                          AI is typing...
                        </Typography>
                      </Box>
                    </Paper>
                  </Box>
                </ListItem>
              )}
            </List>
            <div ref={messagesEndRef} />
          </Box>

          {/* Quick Actions */}
          <Accordion>
            <AccordionSummary expandIcon={<ExpandMoreIcon />}>
              <Typography variant="body2" color="textSecondary">
                Quick Actions
              </Typography>
            </AccordionSummary>
            <AccordionDetails>
              <Box display="flex" flexWrap="wrap" gap={1}>
                {quickActions.map((action, index) => (
                  <Chip
                    key={index}
                    icon={action.icon}
                    label={action.label}
                    variant="outlined"
                    clickable
                    onClick={() => handleQuickAction(action)}
                    sx={{ fontSize: '0.8rem' }}
                  />
                ))}
              </Box>
            </AccordionDetails>
          </Accordion>

          {/* Input Area */}
          <Box sx={{ p: 2, borderTop: 1, borderColor: 'divider' }}>
            <Box display="flex" gap={1}>
              <TextField
                fullWidth
                multiline
                maxRows={4}
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="Ask me about voyage planning, weather, vessel optimization, or anything maritime-related..."
                variant="outlined"
                size="small"
                disabled={isTyping}
              />
              <Button
                variant="contained"
                onClick={handleSendMessage}
                disabled={!inputValue.trim() || isTyping}
                sx={{ minWidth: 'auto', px: 2 }}
              >
                <SendIcon />
              </Button>
            </Box>
            
            {chatMutation.isError && (
              <Alert severity="error" sx={{ mt: 1 }}>
                Failed to connect to AI service. Please check your connection and try again.
              </Alert>
            )}
          </Box>
        </CardContent>
      </Card>
    </Box>
  );
}

export default ChatInterface;
