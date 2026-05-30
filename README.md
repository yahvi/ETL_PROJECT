# Azure ETL Pipeline Project

## Overview

This project is a complete Data Engineering ETL Pipeline built using Python, SQLite, Azure Blob Storage, and automated reporting. The pipeline extracts data from CSV files, performs data cleaning and transformation, stores processed data in a SQLite database, generates visual reports, uploads reports to Azure Blob Storage (optional), and sends automated email notifications.

The project demonstrates the complete ETL (Extract, Transform, Load) process and follows industry-standard data engineering practices.

---

## Features

- CSV Data Extraction
- Data Cleaning and Transformation
- SQLite Database Integration
- Automated ETL Pipeline Execution
- Data Visualization using Matplotlib
- HTML Report Generation
- Azure Blob Storage Integration (Optional)
- Email Automation
- Task Scheduling Automation
- Logging and Error Handling
- Modular Python Architecture

---

## Technologies Used

### Programming Language
- Python

### Libraries
- Pandas
- NumPy
- Matplotlib
- SQLAlchemy
- SQLite3
- Python-dotenv
- Azure Storage Blob
- Jinja2
- Schedule
- smtplib

### Tools
- Visual Studio Code
- Git
- GitHub
- SQLite
- Azure Storage Account (Optional)

---

## Project Architecture

```text
CSV File
    │
    ▼
Data Extraction
    │
    ▼
Data Cleaning & Transformation
    │
    ▼
SQLite Database Storage
    │
    ▼
Visualization & Report Generation
    │
    ├────────► HTML Report
    │
    ├────────► PNG Charts
    │
    ▼
Azure Blob Storage Upload (Optional)
    │
    ▼
Email Notification
```

---

## Project Workflow

### Step 1: Extract
Data is extracted from CSV files stored in the raw data folder.

### Step 2: Transform
Data is cleaned, validated, and transformed into a structured format.

### Step 3: Load
Processed data is loaded into a SQLite database for storage and querying.

### Step 4: Visualization
Charts and graphical reports are generated using Matplotlib.

### Step 5: Reporting
An HTML report is created automatically.

### Step 6: Cloud Storage
Generated reports can be uploaded to Azure Blob Storage.

### Step 7: Email Automation
The generated report is emailed automatically to the configured recipient.

### Step 8: Scheduling
The pipeline can be scheduled for automated execution using Python Schedule.

---

## Folder Structure

```text
ETL_PROJECT/
│
├── data/
│   ├── raw/
│   ├── processed/
│   │   └── etl.db
│   └── archive/
│
├── etl/
│   ├── __init__.py
│   ├── extractor.py
│   ├── transformer.py
│   ├── loader.py
│   ├── azure_loader.py
│   ├── azure_sql_reader.py
│   ├── emailer.py
│   ├── scheduler.py
│   └── viz.py
│
├── reports/
│   ├── charts/
│   ├── html/
│   └── logs/
│
├── templates/
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
├── run_etl.py
├── test_env.py
└── test_extract.py
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ETL_PROJECT.git
```

### 2. Navigate to Project Directory

```bash
cd ETL_PROJECT
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
AZURE_STORAGE_CONNECTION_STRING=your_connection_string
AZURE_CONTAINER_NAME=etl-data

EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
EMAIL_RECEIVER=your_email@gmail.com
```

---

## Running the Project

Run the complete ETL pipeline:

```bash
python run_etl.py
```

---

## Expected Output

After successful execution:

### Database
- SQLite database created and updated

### Reports
- HTML report generated
- PNG chart generated

### Cloud
- Files uploaded to Azure Blob Storage (Optional)

### Email
- Automated email notification sent

---

## Logging

Pipeline execution logs are stored inside:

```text
reports/logs/
```

These logs help in debugging and monitoring the ETL process.

---

## Future Enhancements

- Azure SQL Database Integration
- Power BI Dashboard Integration
- Apache Airflow Scheduling
- Docker Containerization
- CI/CD Pipeline Automation
- Data Validation Framework
- Real-Time Data Processing

---

## Learning Outcomes

This project demonstrates:

- ETL Pipeline Development
- Data Cleaning and Transformation
- Database Management
- Data Visualization
- Cloud Storage Integration
- Email Automation
- Task Scheduling
- Git and GitHub Version Control
- Modular Python Development

---

## Author

**Yahvi**

B.Tech Computer Science Engineering

---

## License

This project is developed for educational and academic purposes.