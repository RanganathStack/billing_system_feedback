# billing_system_feedback
provides endpoint for feedback service

Run the API with:

```bash
uvicorn main:app --app-dir src --reload
```

Feedback endpoints:

```http
POST /feedback
GET /feedback
GET /feedback/{feedback_id}
GET /health
```

Sample request:

```json
{
  "customer_id": 3,
  "bill_id": 1,
  "rating": 5,
  "comments": "Quick billing experience and friendly service."
}
```
