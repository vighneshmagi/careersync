# CareerSync Tech Stack

This document outlines the updated CareerSync prototype for the final submission workflow.

## Frontend
- **HTML5**: Used for the student login page, dashboard, opportunity details page, premium checkout page, and payment success page.
- **CSS3 (Vanilla CSS)**: Custom light-mode styling with:
  - high-contrast white and light-gray surfaces for projector readability
  - CSS variables for consistent color usage
  - Flexbox and Grid for responsive dashboard and checkout layouts
  - conic gradients for the circular AI readiness score

## Backend
- **Python 3.13**: Core application language.
- **Flask**: Lightweight web framework for routing, form handling, sessions, and template rendering.
- **Jinja2**: Server-side templating for dynamic pages.

## Database
- **PostgreSQL**: Target production database for deployed user profiles, opportunities, and premium transactions.
- **Flask-SQLAlchemy / SQLAlchemy**: ORM layer used to define the `User`, `Opportunity`, and `Transaction` tables and interact with the database.

## Core Product Logic
- **Skill-Match Readiness Engine**: Compares stored user skills with stored opportunity requirements and calculates a percentage readiness score.
- **Premium Transaction Flow**: Records a dummy checkout payment, stores the transaction in the database, and upgrades the user account to `Premium`.

## Deployment
- **Render**: Recommended platform for deploying both the Flask backend and a managed PostgreSQL database.
- **Gunicorn**: Production WSGI server for running Flask on Render.
- **pip**: Package installation for project dependencies.
