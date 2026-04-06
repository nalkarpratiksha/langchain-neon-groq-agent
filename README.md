# LangGraph + Neon + Groq Example

A simple AI agent that uses Groq's LLM to run SQL queries on a Neon PostgreSQL database.

## What it does

- Connects to a Neon PostgreSQL database
- Uses Groq's `llama-3.1-8b-instant` model as the AI brain
- The agent creates a `users` table, inserts 10 sample records, and prints them as a markdown table

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and fill in your keys:
   ```
   GROQ_API_KEY=your_groq_api_key
   NEON_CONNECTION_URI=your_neon_connection_string
   ```

   - Get your Groq API key at [console.groq.com](https://console.groq.com)
   - Get your Neon connection string at [console.neon.tech](https://console.neon.tech)

3. Run the agent:
   ```bash
   python main.py
   ```

## Example Output

```
-> Calling run_sql_query({'query': 'CREATE TABLE IF NOT EXISTS users ...'})
   Result: Query executed successfully

-> Calling run_sql_query({'query': 'INSERT INTO users ...'})
   Result: Query executed successfully

| id | name         | email              |
|----|--------------|--------------------|
| 1  | John Doe     | john@example.com   |
| 2  | Jane Doe     | jane@example.com   |
...
```

## Stack

- [LangChain](https://python.langchain.com) — tool calling and message handling
- [Groq](https://groq.com) — fast LLM inference
- [Neon](https://neon.tech) — serverless PostgreSQL
