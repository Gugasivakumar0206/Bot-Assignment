const express = require('express');
const User = require('../models/User');
const { strictAuth } = require('../middleware/auth');

const router = express.Router();

// Get user profile
router.get('/profile', strictAuth, async (req, res) => {
    try {
        res.json({
            success: true,
            user: req.user
        });
    } catch (error) {
        console.error('Get profile error:', error);
        res.status(500).json({
            success: false,
            message: 'Error fetching user profile'
        });
    }
});

// Update user profile
router.put('/profile', strictAuth, async (req, res) => {
    try {
        const { username, profileImage, preferences } = req.body;
        
        // Build update object
        const updateData = {};
        if (username) updateData.username = username;
        if (profileImage) updateData.profileImage = profileImage;
        if (preferences) updateData.preferences = { ...req.user.preferences, ...preferences };

        const user = await User.findByIdAndUpdate(
            req.user.id,
            updateData,
            { new: true, runValidators: true }
        );

        res.json({
            success: true,
            message: 'Profile updated successfully',
            user
        });

    } catch (error) {
        console.error('Update profile error:', error);
        
        if (error.code === 11000) {
            return res.status(400).json({
                success: false,
                message: 'Username already exists'
            });
        }

        if (error.name === 'ValidationError') {
            const messages = Object.values(error.errors).map(err => err.message);
            return res.status(400).json({
                success: false,
                message: messages.join(', ')
            });
        }

        res.status(500).json({
            success: false,
            message: 'Error updating profile'
        });
    }
});

// Delete user account
router.delete('/account', strictAuth, async (req, res) => {
    try {
        await User.findByIdAndDelete(req.user.id);
        
        res.json({
            success: true,
            message: 'Account deleted successfully'
        });

    } catch (error) {
        console.error('Delete account error:', error);
        res.status(500).json({
            success: false,
            message: 'Error deleting account'
        });
    }
});

module.exports = router;