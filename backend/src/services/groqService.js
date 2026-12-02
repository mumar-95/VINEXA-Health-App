const GROQ_API_URL = 'https://api.groq.com/openai/v1/chat/completions';

/**
 * Server-side Groq chat completion proxy.
 * Secrets stay on the server. Do not log API keys or message content.
 */
export async function createChatCompletion(messages) {
  const apiKey = process.env.GROQ_API_KEY;
  const model = process.env.GROQ_MODEL || 'llama-3.3-70b-versatile';
  const timeoutMs = Number(process.env.GROQ_TIMEOUT_MS) || 30000;

  if (!apiKey) {
    const error = new Error('GROQ_API_KEY is missing');
    error.status = 503;
    throw error;
  }

  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);

  try {
    console.info(`[groq] Proxying chat request (model=${model}, messages=${messages.length})`);

    const response = await fetch(GROQ_API_URL, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${apiKey}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        model,
        messages,
      }),
      signal: controller.signal,
    });

    if (!response.ok) {
      const error = new Error(`Groq upstream error (${response.status})`);
      error.status = response.status >= 500 ? 502 : response.status;
      throw error;
    }

    const data = await response.json();
    return {
      id: data.id,
      model: data.model || model,
      choices: data.choices ?? [],
      usage: data.usage,
    };
  } catch (error) {
    if (error.name === 'AbortError') {
      const timeoutError = new Error('Groq request timed out');
      timeoutError.status = 504;
      throw timeoutError;
    }
    throw error;
  } finally {
    clearTimeout(timer);
  }
}
