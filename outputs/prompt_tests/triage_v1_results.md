# Test results: triage_v1

Run: 2026-12-15 13:11, model gemini-3.5-flash-lite

| Test | Input | Expected / note | Result |
|---|---|---|---|
| Test 1 | I was charged twice this month, please refund one payment. | billing, high | PASS |
| Test 2 | How do I download last year's invoices? | billing, low | PASS |
| Test 3 | The mobile app crashes when I open my order history. | technical, medium | PASS |

Passed 3 of 3.

## Answers

### Test 1

```json
{"category": "billing", "priority": "high"}
```

### Test 2

{"category": "billing", "priority": "low"}

### Test 3

{"category": "technical", "priority": "medium"}
