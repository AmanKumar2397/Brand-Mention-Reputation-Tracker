# Brand Mention & Reputation Tracker — Starter Scaffold

This repository contains a starter scaffold (FastAPI backend + React frontend) to prototype the brand mention tracker.

To run locally:
- Install Docker & Docker Compose
- `docker-compose up --build`

Backend is at http://localhost:8000
Frontend is at http://localhost:3000

Note: This scaffold uses an in-memory mentions list for demo. Connectors are simple polling stubs. Replace with persistent stores (Elasticsearch/Postgres) and robust connectors for production.
