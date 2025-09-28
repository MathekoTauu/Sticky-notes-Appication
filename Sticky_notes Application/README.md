# Sticky Notes Application

A clean and simple Django-based web application for managing personal sticky notes.

## Overview

This project is a minimalist note-taking application built with Django that allows users to create, view, edit, and delete personal notes. The interface features a modern, responsive design with clean typography and intuitive navigation.

## Features

- **Create Notes**: Add new sticky notes with a title and content
- **View All Notes**: Browse all your notes in a clean, organized list
- **Edit Notes**: Update existing notes easily
- **Delete Notes**: Remove notes with confirmation dialogs
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Modern UI**: Clean interface with professional styling and smooth interactions

## Technology Stack

- **Backend**: Django (Python web framework)
- **Frontend**: HTML5, CSS3 with modern styling
- **Database**: SQLite (default Django database)
- **Fonts**: Inter font family for improved readability
- **Styling**: CSS with custom properties for consistent theming

## Quick Start

### Option 1: Development Server

1. Navigate to the project directory:
   ```bash
   cd "sticky_notes_task"
   ```

2. Start the Django development server:
   ```bash
   python manage.py runserver
   ```

3. Open your web browser and go to:
   ```
   http://127.0.0.1:8000/
   ```

### Option 2: Docker

1. **Build and start the application:**
   ```sh
   docker compose up --build
   ```

2. **Access the application:**
   - The Django app will be available at [http://localhost:8000](http://localhost:8000)

## Docker Configuration

- **Python Version:** 3.13-slim
- **Database:** SQLite (`db.sqlite3`)
- **Port:** 8000 (mapped to host)

To persist the database between container runs, uncomment the volumes line in `docker-compose.yml`:
```yaml
volumes:
  - ./db.sqlite3:/app/db.sqlite3
```

## Project Structure

- **Models**: `StickyNote` model with title, content, and timestamp fields
- **Views**: CRUD operations for note management
- **Templates**: Clean, semantic HTML with modern styling
- **Static Files**: CSS with custom properties and responsive design

## Design Philosophy

The application prioritizes simplicity and usability with a focus on:
- Clean, distraction-free interface
- Intuitive navigation and user flow
- Responsive design for all devices
- Accessible and semantic HTML structure
- Modern CSS with consistent visual hierarchy
