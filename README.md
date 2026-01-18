# Santander Dev Week – Python ETL Project

This repository contains a simple and reproducible ETL (Extract, Transform, Load) pipeline built with Python.

The focus of this project is not the data source itself, but the ability to structure a clear data flow: extracting raw data, transforming it into something useful, and loading the final result for downstream use.

---

## Project Overview

The pipeline follows three clear stages:

- **Extract**  
  Reads user data from a CSV file.

- **Transform**  
  Handles basic data quality issues (empty names, extra spaces) and generates a personalized message for each user.

- **Load**  
  Saves the processed dataset into a new CSV file, ready to be consumed by another system or analysis.

This setup reflects common real-world data workflows, where input data is often imperfect and needs validation and transformation before being used.

---

## Project Structure

```
santander-devweek-etl/
├─ data/
│  ├─ input/
│  │  └─ users.csv
│  └─ output/
├─ src/
│  ├─ etl.py
│  └─ message_generator.py
├─ requirements.txt
└─ README.md
```

---

## How to Run

1. Create and activate a virtual environment

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the ETL pipeline:

```bash
python src/etl.py
```

After execution, the output file will be generated at:

```
data/output/users_with_messages.csv
```

---

## Notes

- No external APIs are used, ensuring the pipeline is fully reproducible.
- The input dataset intentionally includes minor inconsistencies to simulate real-world data conditions.
