# Getting Your Grok API Key

## What is Grok?

Grok is an AI assistant developed by xAI (Elon Musk's AI company). It's designed to be helpful, truthful, and harmless, with a unique personality and access to real-time information.

## How to Get Your API Key

### Step 1: Visit x.ai Console
Go to: **https://console.x.ai**

### Step 2: Sign Up / Log In
- Create an account or log in with your existing credentials
- You may need to verify your email

### Step 3: Navigate to API Keys
- Once logged in, go to the API Keys section
- Click "Create New API Key"

### Step 4: Generate Key
- Give your key a descriptive name (e.g., "HealthClear Development")
- Copy the generated API key immediately (it won't be shown again)

### Step 5: Add to HealthClear

1. Create a `.env` file in the `backend` directory (if not exists):
```bash
cd backend
cp .env.example .env
```

2. Open `.env` and add your key:
```bash
GROK_API_KEY=xai-your-actual-api-key-here
```

3. Restart the backend server:
```bash
python -m app.main
```

## Testing the AI Service

### Using Swagger UI
1. Open http://localhost:8000/api/docs
2. Find the "AI Assistant 🤖" section
3. Try the `/api/ai/chat` endpoint

### Example Request
```json
{
  "messages": [
    {
      "role": "user",
      "content": "What should I know before getting knee replacement surgery?"
    }
  ],
  "context": {
    "user_location": "Pune",
    "insurance_type": "private"
  }
}
```

### Example Response
```json
{
  "response": "Knee replacement surgery is a major procedure...",
  "confidence": 0.85,
  "sources": ["Grok AI", "HealthClear Knowledge Base"],
  "suggested_actions": ["estimate_cost", "search_providers"]
}
```

## API Pricing

Check the latest pricing at: https://x.ai/pricing

**Note**: Grok API is currently in beta. Pricing and availability may change.

## Troubleshooting

### Error: "AI service is not configured"
- Make sure `GROK_API_KEY` is set in your `.env` file
- Restart the backend server after adding the key

### Error: 401 Unauthorized
- Check that your API key is correct
- Ensure there are no extra spaces in the `.env` file

### Error: 429 Too Many Requests
- You've hit the rate limit
- Wait a few minutes and try again
- Consider upgrading your plan

## Alternative: Run Without AI (Optional)

If you don't have a Grok API key yet, the platform will still work! The AI chat feature will show a message that it's not configured, but all other features (bill verification, cost estimation, provider search) will work normally.

---

**Need Help?** Check the xAI documentation: https://docs.x.ai
