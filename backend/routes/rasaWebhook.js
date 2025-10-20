const express = require('express');
const Chat = require('../models/Chat');

const router = express.Router();

// Webhook for Rasa to send responses (if needed for two-way communication)
router.post('/', async (req, res) => {
    try {
        const { sender, message } = req.body;
        
        console.log('Rasa Webhook received:', { sender, message });
        
        // If Rasa needs to directly store responses in the future
        // This endpoint can be extended based on requirements
        
        res.json({ 
            status: 'received',
            message: 'Webhook processed successfully'
        });
    } catch (error) {
        console.error('Rasa webhook error:', error);
        res.status(500).json({ 
            status: 'error',
            message: 'Internal server error'
        });
    }
});

// Health check for Rasa webhook
router.get('/health', (req, res) => {
    res.json({ 
        status: 'OK',
        service: 'Rasa Webhook',
        timestamp: new Date().toISOString()
    });
});

module.exports = router;