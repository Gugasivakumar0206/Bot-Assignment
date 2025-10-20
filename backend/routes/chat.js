const express = require('express');
const router = express.Router();

// Simple in-memory storage for demo
let chatStorage = [];

// Save chat message
router.post('/save', async (req, res) => {
  try {
    const { userId, userMessage, botResponse } = req.body;
    
    const chat = {
      userId,
      userMessage,
      botResponse,
      timestamp: new Date()
    };
    
    chatStorage.push(chat);
    
    // Keep only last 100 messages
    if (chatStorage.length > 100) {
      chatStorage = chatStorage.slice(-50);
    }
    
    res.status(201).json({ message: 'Chat saved successfully', chat });
  } catch (error) {
    console.error('Error saving chat:', error);
    res.status(500).json({ error: 'Failed to save chat' });
  }
});

// Get chat history for a user
router.get('/history/:userId', async (req, res) => {
  try {
    const { userId } = req.params;
    const userChats = chatStorage
      .filter(chat => chat.userId === userId)
      .sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp))
      .slice(0, 20);
    
    res.json(userChats);
  } catch (error) {
    console.error('Error fetching chat history:', error);
    res.json([]);
  }
});

module.exports = router;