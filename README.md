# Data Engineering Copilot Hub

A central portal for AI engineering applications,
data engineering platforms, open-source projects,
Databricks engineering labs and learning resources.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Add an application

Add an entry to apps.json with its name, icon, category,
status, description, features and optional application
and GitHub URLs.

## Architecture

The hub is a navigation portal. Existing applications
retain their independent deployments and sessions.

## Website

https://dataengineeringcopilot.com/
