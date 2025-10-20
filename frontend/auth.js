const express = require('express');
const jwt = require('jsonwebtoken');
const router = express.Router();

// Simple login for testing
router.post('/login', (req, res) => {
  const { username, password } = req.body;
  
  // For testing, accept any credentials
  const token = jwt.sign(
    { id: 'test-user-id', username: username || 'testuser' },
    process.env.JWT_SECRET || 'fallback_secret',
    { expiresIn: '7d' }
  );
  
  res.json({
    success: true,
    token,
    user: { id: 'test-user-id', username: username || 'testuser' }
  });
});

// Simple register for testing
router.post('/register', (req, res) => {
  const { username, email, password } = req.body;
  
  const token = jwt.sign(
    { id: 'new-user-id', username: username || 'newuser' },
    process.env.JWT_SECRET || 'fallback_secret',
    { expiresIn: '7d' }
  );
  
  res.json({
    success: true,
    token,
    user: { id: 'new-user-id', username: username || 'newuser', email }
  });
});

module.exports = router;