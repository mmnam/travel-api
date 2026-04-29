# Travel API

A simple REST API built with Flask and SQLAlchemy to manage travel destinations.

## Features

- Get all travel destinations
- Get a destination by ID
- Add a new destination
- Update an existing destination
- Delete a destination
- Store data using SQLite
- Return data in JSON format

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/destinations` | Get all destinations |
| GET | `/destinations/<id>` | Get a destination by ID |
| POST | `/destinations` | Add a new destination |
| PUT | `/destinations/<id>` | Update a destination |
| DELETE | `/destinations/<id>` | Delete a destination |

## Example Request Body

Use this JSON body when creating a new destination with `POST /destinations`:

```json
{
  "destination": "Tokyo",
  "country": "Japan",
  "rating": 9.5
}