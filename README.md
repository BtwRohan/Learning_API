# Teaching API

A small Python project for demonstrating FastAPI and asynchronous tasks.

## Files

- `main.py` - A FastAPI application with a single root endpoint.
- `async.py` - A standalone example showing concurrent tasks with `asyncio`.

## Requirements

- Python 3.9 or newer
- FastAPI
- Uvicorn

Install the API dependencies:

```powershell
py -m pip install fastapi uvicorn
```

## Run the FastAPI application

From the project directory:

```powershell
py -m uvicorn main:app --reload
```

Open the API at:

- Root endpoint: http://127.0.0.1:8000/
- Interactive documentation: http://127.0.0.1:8000/docs

The root endpoint returns:

```json
{
  "message": "Hello,World"
}
```

## Run the async example

```powershell
py async.py
```

This example starts two tasks concurrently. The first task finishes after 5 seconds and the second task finishes after 1 second.
