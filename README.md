# Token Usage & Cost Tracking

## Objective

Track LLM token usage and estimate API cost per interview session using Gemini 2.5 Flash.

---

## Features

- Prompt Token Tracking
- Completion Token Tracking
- Cost Estimation
- JSON Session Logging

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Configure API Key

Create a `.env` file.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Run

```bash
python app.py
```

---

## Example Output

```json
{
    "prompt_tokens": 320,
    "completion_tokens": 150,
    "estimated_cost_usd": 0.0012
}
```