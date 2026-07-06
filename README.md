# Django Advanced Todo Application

This repository contains my implementation of an advanced Django Todo application created by following the **"30 Days of Django"** tutorial series by **Code with Stein**.

The project was built to practice real-world Django development concepts, including user authentication, CRUD operations, database relationships, permissions, forms, pagination, search functionality, Tailwind CSS integration, and email configuration.

## 🚀 Project Overview

This project is a task management application where authenticated users can manage their personal tasks and categories.

Users can:

- Create, edit, delete, and complete tasks
- Organize tasks using categories
- Search through their tasks
- View only their own tasks and categories
- Securely manage their data based on authentication
- Register, log in, and log out

The goal of this project was to understand how Django handles user-based data access, database relationships, and building a complete CRUD application with authentication and a modern frontend styling approach.

## 🛠️ Tech Stack

- Python 3.13.3
- Django 6.0.6
- SQLite (development database)
- HTML / CSS (Django Templates)
- Tailwind CSS
- Django Authentication System
- Django Forms
- Email Backend (Console)

## 📚 Key Concepts Practiced

- Django project and app structure
- Models, migrations, and Django ORM
- Database relationships:
  - User-to-task relationships
  - User-to-category relationships
  - Foreign keys
- CRUD operations:
  - Create tasks
  - Update tasks
  - Delete tasks
  - Mark tasks as completed
- User authentication:
  - Sign up
  - Login
  - Logout
- User-based permissions and data filtering
- Function-based views (FBVs)
- URL routing and request handling
- Template inheritance
- Forms and validation
- Search functionality
- Pagination using Django Paginator
- Static files and Tailwind CSS integration
- Email configuration and backend setup
- Admin panel customization

## 🎯 Features Implemented

### Task Management

- Create new tasks
- Edit existing tasks
- Delete tasks
- Mark tasks as completed
- Display tasks dynamically from the database

### Categories

- Create and manage task categories
- Assign tasks to categories
- Display categories belonging only to the authenticated user

### User Data Isolation

- Users can only access their own:
  - Tasks
  - Categories
  - Related data

- Implemented user-based filtering to prevent access to other users' information

### Search

- Search tasks by keywords
- Filter results based on the authenticated user's data

### Authentication

- User registration
- Secure login/logout functionality
- Protected views using authentication requirements

### UI Styling

- Integrated Tailwind CSS
- Built responsive layouts using utility classes
- Styled forms, navigation, buttons, and task interfaces

### Email System

- Configured Django email functionality
- Tested email sending using the console backend
- Learned concepts required for external email providers such as Mailgun and Mailjet

## 📖 Purpose

This project was created as a practical Django learning project to understand how to build a complete authenticated web application.

It helped strengthen my knowledge of Django's MTV architecture, ORM-based database design, user permissions, CRUD workflows, and building scalable application features following real-world development patterns.