import path from 'node:path';
import { fileURLToPath } from 'node:url';
import cors from 'cors';
import dotenv from 'dotenv';
import express from 'express';
import { groqRouter } from './routes/groq.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
dotenv.config({ path: path.resolve(__dirname, '../.env') });


const app = express();
const port = Number(process.env.PORT) || 3001;

app.use(cors({ origin: true }));
app.use(express.json({ limit: '32kb' }));

app.get('/api/health', (_req, res) => {
  res.json({ status: 'ok', service: 'vinexa-health-atm' });
});

app.use('/api/groq', groqRouter);

app.use((err, _req, res, _next) => {
  console.error('[server] Unhandled error:', err?.message || 'unknown');
  res.status(500).json({ error: 'Internal server error' });
});

app.listen(port, () => {
  console.log(`[server] VINEXA Health ATM API listening on http://localhost:${port}`);
  if (!process.env.GROQ_API_KEY) {
    console.warn('[server] GROQ_API_KEY is not set. Groq proxy will reject requests until configured.');
  }
});
