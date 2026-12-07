
# Golf Performance & Tournament Tracker

A web application designed for competitive golfers to record golf rounds, track tournament results, and analyze their performance over time. The goal is to provide golfers with a simple platform to monitor scoring trends, review previous rounds, and identify areas for improvement.

## Project Goals

- Create a centralized platform for golf performance tracking.
- Allow golfers to record and review tournament results.
- Calculate scoring averages and other performance statistics.
- Visualize performance trends over time.

## Planned Features

- **User Management:** Account registration, login, and golfer profiles.
- **Round Tracking:** Record golf rounds and tournament results.
- **Performance Analytics:** Calculate scoring averages and track golf statistics.
- **Performance Dashboard:** Review previous rounds and visualize performance trends.

## Technologies

- **Python and Flask:** Backend application logic and web requests.
- **HTML and Jinja:** Frontend page structure and templates.
- **CSS:** Responsive user interface.
- **SQLite / JSON:** Data storage, depending on implementation stage.
- **Docker:** Application containerization.
- **GitHub Actions:** Automated testing and CI/CD.
- **Google Cloud Platform:** Planned cloud deployment.

## AI Integration Strategy

AI tools will support development through code generation, debugging, documentation, and code reviews. GitHub Copilot will assist with coding, while ChatGPT will help with architecture, troubleshooting, and development planning.

## Project Management

- [Jira Project](https://bmc-team-yykhhx9v.atlassian.net/jira/software/projects/GPT/summary)
- [Confluence Project Documentation](https://golfperformancetracker.atlassian.net/wiki/external/OGQ0YzZkNmU1MzY4NGE0MWE0MWM0NWYyODRkODlkM2Y)

## Installation and Run

### Requirements

- Python 3.10 or newer
- pip

### Clone the Repository

```bash
git clone https://github.com/Alexnordstroem/Golf-tournament-tracker.git
cd Golf-tournament-tracker
```

### Create and Activate a Virtual Environment

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### Install Dependencies and Start the Application

```powershell
py -m pip install -r requirements.txt
py app.py
```

Open http://127.0.0.1:5000 in your browser.

## Current Development Status

The initial application supports tournament entry, score validation, tournament history, combined score calculations, and local JSON storage.

Additional features, including user accounts, expanded performance statistics, and a performance dashboard, are planned for future development.

## What I Learned

This project provides practical experience with Python, Flask, web development, data storage, software project management, and AI-assisted development. It also demonstrates how software engineering concepts can be applied to sports performance analysis.
