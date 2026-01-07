# Asana RL Seed Data

**Project Name:** `asana-rl-seed-data`

**Description:**
This Python project generates realistic seed data for a simulated Asana enterprise workspace. It creates organizations, teams, projects, tasks, users, and comments to closely replicate real-world enterprise workflows. The dataset is designed for training and evaluating reinforcement learning (RL) agents that automate task and project management.

## Features

* Generates users, teams, and team memberships
* Creates projects with sections, tasks, and subtasks
* Simulates task attributes: assignees, due dates, completion status
* Maintains realistic distributions for task creation, completion, and project workloads
* Uses default configuration values for scalable and reproducible data generation (no `.env` file required)

## Folder Structure

```
asana-rl-seed-data/
├── README.md
|__.env.example
├── requirements.txt
├── schema.sql
├── src/
│   ├── main.py
│   ├── generators/
│   │   ├── users.py
│   │   ├── teams.py
│   │   ├── projects.py
│   │   └── tasks.py
│   ├── utils/
│   │   └── db.py
├── prompts/                # Optional LLM prompts for task generation
└── output/
    └── asana_simulation.sqlite
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Ram-311/asana-rl-seed-data
cd asana-rl-seed-data
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the main script to generate the database:

```bash
python src/main.py
```

This will generate a SQLite database at `output/asana_simulation.sqlite` with all the tables populated.

## Notes

* The project uses default values defined in the script (no `.env` file needed).
* All IDs (organization, teams, users, tasks, etc.) are UUIDs to simulate real-world unique identifiers.
* The database is regenerated on each run to ensure reproducibility.
