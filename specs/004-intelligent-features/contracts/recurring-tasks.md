# API Contract: Recurring Tasks

## Overview
This document defines the API contract for recurring tasks functionality in the Todo App.

## Endpoints

### Create Recurring Task
- **Endpoint**: `POST /tasks`
- **Description**: Creates a new task, optionally with recurring properties
- **Request Body**:
```json
{
  "title": "string, required",
  "description": "string, optional, default: \"\"",
  "priority": "string, optional, default: \"Medium\", values: [\"High\", \"Medium\", \"Low\"]",
  "tags": "array of strings, optional, default: []",
  "isRecurring": "boolean, optional, default: false",
  "frequency": "string, optional if isRecurring is false, values: [\"daily\", \"weekly\", \"monthly\"]",
  "dueDate": "string (ISO 8601 format), optional",
  "baseDate": "string (ISO 8601 format), optional, default: current datetime"
}
```
- **Response**: 201 Created with the created task object
- **Error Responses**: 400 Bad Request if validation fails

### Update Task (with recurring properties)
- **Endpoint**: `PUT /tasks/{id}`
- **Description**: Updates an existing task, including recurring properties
- **Request Body**: Same as Create Task
- **Response**: 200 OK with the updated task object
- **Error Responses**: 404 Not Found if task doesn't exist, 400 Bad Request if validation fails

### Complete Task
- **Endpoint**: `PATCH /tasks/{id}/complete`
- **Description**: Marks a task as complete; if it's recurring, creates a new instance
- **Response**: 200 OK with the completed task and, if recurring, the new task instance
- **Error Responses**: 404 Not Found if task doesn't exist

### List Tasks with Recurring Info
- **Endpoint**: `GET /tasks`
- **Description**: Lists all tasks, including recurring properties
- **Query Parameters**:
  - `isRecurring`: boolean, filter for recurring tasks only
  - `frequency`: string, filter by frequency (daily, weekly, monthly)
  - `overdue`: boolean, filter for overdue tasks
- **Response**: 200 OK with array of task objects