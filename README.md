
# Student Course API

## Project Description

Student Course API is a simple backend application
developed using Python and Flask for a university
student portal.

It provides fictional course information through
REST API endpoints in JSON format.

## Technologies Used

- Python
- Flask
- Flask-Cors
- Gunicorn

## API Endpoints

### 1. Health Check
GET /api/health

Checks if the API is running.

### 2. Course List
GET /api/courses

Returns all available fictional courses.

### 3. Single Course
GET /api/courses/1

Returns the course with ID 1.

### 4. Invalid Course
GET /api/courses/9999

Returns a 404 error if the course does not exist.

## Installation

Install the required dependencies:

pip install -r requirements.txt

## Run the Application

python app.py

## Deployment

The application can be deployed to Render
using the following commands.

Build Command:
pip install -r requirements.txt

Start Command:
gunicorn app:app

## Database

This prototype uses fictional sample data.
It does not currently connect to a database.

## Developer

System Integration and Architecture
Lesson 3 Laboratory Activity
