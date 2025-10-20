const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');
const chatRoutes = require('./routes/chat');

const app = express();

// Middleware
app.use(cors());
app.use(express.json());

// MongoDB connection (optional - will work without DB too)
try {
  mongoose.connect('mongodb://localhost:27017/tamilnadu-tourism', {
    useNewUrlParser: true,
    useUnifiedTopology: true,
  });
  console.log('✅ Connected to MongoDB');
} catch (error) {
  console.log('⚠️ MongoDB not connected, using in-memory storage');
}

// Routes
app.use('/api/chat', chatRoutes);

// Root endpoint
app.get('/', (req, res) => {
  res.json({ 
    message: 'Tamil Nadu Tourism Backend is running!',
    status: 'active',
    timestamp: new Date().toISOString()
  });
});

// Health check endpoint
app.get('/api/health', (req, res) => {
  res.json({ 
    status: 'Backend is running!',
    timestamp: new Date().toISOString()
  });
});

// Chat message endpoint
app.post('/api/chat/message', async (req, res) => {
  try {
    const { message, sender = 'user' } = req.body;
    
    console.log('📨 Received message:', message, 'from:', sender);
    
    // Forward to Rasa server
    const rasaResponse = await fetch('http://localhost:5005/webhooks/rest/webhook', {
      method: 'POST',
      headers: { 
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ 
        message: message, 
        sender: sender 
      })
    });
    
    if (!rasaResponse.ok) {
      throw new Error(`Rasa server error: ${rasaResponse.status}`);
    }
    
    const rasaData = await rasaResponse.json();
    console.log('🤖 Rasa response:', rasaData);
    
    res.json(rasaData);
    
  } catch (error) {
    console.error('❌ Backend error:', error.message);
    res.status(500).json([{
      text: "Sorry, I'm having trouble connecting to the tourism assistant. Please make sure the Rasa server is running and try again."
    }]);
  }
});

// Chat history endpoint
app.get('/api/chat/history/:userId', async (req, res) => {
  try {
    const { userId } = req.params;
    console.log('📖 Fetching history for user:', userId);
    
    // Return empty array for now (can be connected to DB later)
    res.json([]);
    
  } catch (error) {
    console.error('❌ History error:', error);
    res.json([]);
  }
});

const PORT = 3000;
app.listen(PORT, () => {
  console.log(`🚀 Backend server running on http://localhost:${PORT}`);
  console.log(`📊 Health check: http://localhost:${PORT}/api/health`);
  console.log(`💬 Chat endpoint: POST http://localhost:${PORT}/api/chat/message`);
});