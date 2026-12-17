# Book Inventory System

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the server from this directory:

```powershell
uvicorn main:app --reload --port 8000
```

Open http://127.0.0.1:8000/docs to try the endpoints in Swagger UI. Data is stored in memory and resets when the server restarts.

Run the unit tests with `pytest`. GitHub Actions also runs them for pushes and pull requests to `main`.

Example `POST /books` request body:

```json
{"id":1,"title":"The Hobbit","author":"J.R.R. Tolkien","price":12.99}
```
