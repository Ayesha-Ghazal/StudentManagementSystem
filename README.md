# Student Management System

A simple Flask + Microsoft SQL Server CRUD application for DevOps Assignment 2.

## Local setup
1. Install Python, Microsoft SQL Server, and ODBC Driver 18 for SQL Server.
2. Create a database named `StudentDB` in SSMS.
3. Copy `.env.example` to `.env` and set your SQL Server credentials.
4. Activate your virtual environment and install packages:
   `pip install -r requirements.txt`
5. Run: `python app.py`
6. Open `http://127.0.0.1:5000`.

The application creates the `Students` table automatically when the database is reachable.
For local Windows execution, set `DB_SERVER` to your SQL Server instance, e.g. `localhost\\SQLEXPRESS`.

## Tests
`pytest -v`

## Docker
`docker compose up -d --build`
Then open `http://localhost:5000`.

## Terraform
From `terraform/`: run `terraform init`, `terraform validate`, `terraform plan`,
`terraform apply`, `terraform output`, and finally `terraform destroy`.
Terraform creates a Docker network and a Docker volume as two infrastructure resources.
The Compose stack uses its own named volume; Terraform resources demonstrate IaC separately.

## Ansible
From project root, run:
`ansible-playbook -i ansible/inventory.ini ansible/playbook.yml`
Run it a second time to demonstrate idempotency (the second run should report no changes).

## Git branch workflow
Create `main` and `development`, create a feature branch from development,
make changes and merge the feature branch into development.
