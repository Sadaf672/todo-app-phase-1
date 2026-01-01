# API Contract: Notification System

## Overview
This document defines the API contract for the notification system in the Todo App.

## Endpoints

### Get Notification Settings
- **Endpoint**: `GET /notifications/settings`
- **Description**: Retrieves the current notification settings
- **Response**:
```json
{
  "enabled": "boolean, whether notifications are enabled",
  "checkInterval": "integer, seconds between checks for due tasks, default: 60",
  "permissionGranted": "boolean, whether notification permission has been granted"
}
```

### Update Notification Settings
- **Endpoint**: `PUT /notifications/settings`
- **Description**: Updates notification settings
- **Request Body**:
```json
{
  "enabled": "boolean, optional",
  "checkInterval": "integer, optional, min: 30, max: 3600"
}
```
- **Response**: 200 OK with updated settings

### Request Notification Permission
- **Endpoint**: `POST /notifications/permission`
- **Description**: Requests permission for notifications (if applicable)
- **Response**: 200 OK with permission status
- **Response Body**:
```json
{
  "granted": "boolean, whether permission was granted"
}
```

### Get Due Tasks
- **Endpoint**: `GET /notifications/due-tasks`
- **Description**: Gets a list of tasks that are due or overdue
- **Response**: 200 OK with array of task objects that are due

### Trigger Notification for Task
- **Endpoint**: `POST /notifications/trigger/{taskId}`
- **Description**: Manually triggers a notification for a specific task
- **Response**: 200 OK if notification was triggered successfully
- **Error Responses**: 404 Not Found if task doesn't exist