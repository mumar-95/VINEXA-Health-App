import { Router } from 'express';
import { createChatCompletion } from '../services/groqService.js';

export const groqRouter = Router();

/**
 * Foundation endpoint for future checkup AI calls.
 * The welcome page must not call this route in Phase 1.
 */
groqRouter.post('/chat', async (req, res) => {
  try {
    const { messages } = req.body ?? {};

    if (!Array.isArray(messages) || messages.length === 0) {
      return res.status(400).json({
        error: 'Invalid request: messages must be a non-empty array.',
      });
    }

    for (const message of messages) {
      if (
        !message ||
        typeof message !== 'object' ||
        typeof message.role !== 'string' ||
        typeof message.content !== 'string'
      ) {
        return res.status(400).json({
          error: 'Invalid request: each message needs string role and content.',
        });
      }
    }

    if (!process.env.GROQ_API_KEY) {
      return res.status(503).json({
        error: 'Groq is not configured on the server.',
      });
    }

    const result = await createChatCompletion(messages);
    return res.json(result);
  } catch (error) {
    const status = error.status || 502;
    console.error('[groq] Request failed:', error.message || 'unknown');
    return res.status(status).json({
      error: 'Unable to complete Groq request.',
    });
  }
});
