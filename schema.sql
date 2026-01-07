PRAGMA foreign_keys = ON;

CREATE TABLE organizations (
  organization_id TEXT PRIMARY KEY,
  name TEXT,
  domain TEXT,
  created_at TIMESTAMP
);

CREATE TABLE teams (
  team_id TEXT PRIMARY KEY,
  organization_id TEXT,
  name TEXT,
  function TEXT,
  FOREIGN KEY (organization_id) REFERENCES organizations(organization_id)
);

CREATE TABLE users (
  user_id TEXT PRIMARY KEY,
  full_name TEXT,
  email TEXT,
  job_title TEXT,
  role TEXT,
  joined_at TIMESTAMP
);

CREATE TABLE team_memberships (
  team_id TEXT,
  user_id TEXT,
  FOREIGN KEY (team_id) REFERENCES teams(team_id),
  FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE TABLE projects (
  project_id TEXT PRIMARY KEY,
  team_id TEXT,
  name TEXT,
  project_type TEXT,
  created_at TIMESTAMP,
  archived BOOLEAN,
  FOREIGN KEY (team_id) REFERENCES teams(team_id)
);

CREATE TABLE sections (
  section_id TEXT PRIMARY KEY,
  project_id TEXT,
  name TEXT,
  FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

CREATE TABLE tasks (
  task_id TEXT PRIMARY KEY,
  project_id TEXT,
  section_id TEXT,
  parent_task_id TEXT,
  name TEXT,
  description TEXT,
  assignee_id TEXT,
  due_date DATE,
  completed BOOLEAN,
  created_at TIMESTAMP,
  completed_at TIMESTAMP,
  FOREIGN KEY (project_id) REFERENCES projects(project_id),
  FOREIGN KEY (section_id) REFERENCES sections(section_id),
  FOREIGN KEY (assignee_id) REFERENCES users(user_id),
  FOREIGN KEY (parent_task_id) REFERENCES tasks(task_id)
);

CREATE TABLE comments (
  comment_id TEXT PRIMARY KEY,
  task_id TEXT,
  user_id TEXT,
  body TEXT,
  created_at TIMESTAMP,
  FOREIGN KEY (task_id) REFERENCES tasks(task_id),
  FOREIGN KEY (user_id) REFERENCES users(user_id)
);
