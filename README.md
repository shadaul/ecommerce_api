# E-Commerce API (FastAPI)

This repository contains the foundational setup for a RESTful web service built with Python and FastAPI. It serves as the starting point for a backend service handling e-commerce logic.

## Current Features

* **FastAPI Initialization:** Minimal and efficient application setup.
* **ASGI Server Integration:** Configured to run locally using Uvicorn.
* **Basic Routing:** Implementation of a standard `GET` endpoint (`/cart`) that returns data in JSON format.
* **Auto-Generated Documentation:** Built-in interactive API documentation (Swagger UI) available out-of-the-box at `/docs`.

## Local Development Setup

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate