# Changelog - Library Management System (Grade 12 Project)

All notable modifications and milestones for this sub-project are documented here with timestamps, reasons, and goals.

---

### [2026-11-26 21:24:00 IST] - Project Initialization & Schema Deployment
- **Reason:** User requested a dedicated sub-folder for Library Management replicating the structure, database, CLI, and Class 12 documentation of the primary Banking project.
- **Goal:** Build a functional, CBSE Class 12 compliant library catalog and circulation system.
- **Completed Deliverables:**
  - `database.py`: Connects to `library_management` database on `localhost:3306` with credentials `root` / `anshu`.
  - `test_connection.py`: Verification utility.
  - `library_management.sql`: Schema for `books` and `issue_records` tables with foreign key constraints, 10 realistic titles, 15 circulation records, and practical viva queries.
  - Initialized and loaded into MySQL database `library_management`.
  - `main.py`: Interactive CLI with 8 menu options for adding books, issuing, returning with fine calculation, searching, and viewing catalog/circulation statistics.
  - `PROJECT_REPORT.md`: Comprehensive, print-ready Class 12 project documentation featuring the Delhi Public Library field visit story, DDC cataloging, online vs offline analysis, problems faced, ER diagrams, SQL, and Python code.
  - `README.md`: Quick-start documentation.

### [2026-11-30 18:25:00 IST] - GitHub & Windows Compatibility Packaging
- **Reason:** Prepare `LibraryManagement/` for GitHub distribution to friends on Windows.
- **Goal:** Enable 1-click setup and execution on Windows without hardcoded Mac/local passwords.
- **Changes Made:**
  - Updated `database.py` to support `db_config.json` with first-run interactive setup.
  - Added `setup_db.py`, `requirements.txt`, `start.bat`, and local gitignored `db_config.json`.
  - Added UTF-8 `sys.stdout.reconfigure` to `main.py` for Windows terminal Rupee (`₹`) support.
  - Updated `README.md` with Windows instructions.
