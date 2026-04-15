# BIT-FILES (College Dump)

## 🎯 Vision

BIT-FILES is a production-grade system designed to collect, organize, and serve all college academic resources (notes, PDFs, materials) in a structured, searchable, and scalable way.

This is not a script or side project.
This is a **startup-level product** being engineered for real-world usage.

---

## 🧠 Engineering Philosophy

All code must be written as if it will:

* Handle real users
* Scale to large datasets
* Run in production environments

Priorities:

1. Scalability
2. Reliability
3. Maintainability
4. Security
5. Performance

Every implementation must reflect **senior-level engineering standards**.

---

## 🏗️ System Overview

### Current Stack

* Python (Scraper + Processing Pipeline)
* Supabase (Storage + Database)

### Planned Stack

* FastAPI (Backend API)
* React + Tailwind (Frontend)
* Vercel (Deployment)

---

## 📂 Project Structure

```
core/         → shared config, logging, utilities
scraper/      → scraping entrypoints and crawl logic
downloader/   → download orchestration (HTTP + Drive)
storage/      → Supabase storage client
db/           → Supabase DB helpers
scripts/      → CLI entrypoints (scrape/upload)
api/          → FastAPI routes

data/         → Structured metadata (JSON/logs)
downloads/    → Temporary local storage (ignored in Git)
```

---

## ⚙️ Core Pipeline

1. Crawl professor pages
2. Extract resource links
3. Download files in structured folders
4. Upload files to Supabase Storage
5. Store metadata in database

---

## 🔒 Security Rules (STRICT)

* NEVER hardcode:

    * API keys
    * tokens
    * credentials

* ALWAYS use:

    * environment variables (.env)

* NEVER expose:

    * personal emails
    * local file paths
    * system-specific data

* Sensitive files must be ignored via `.gitignore`

---

## 📈 Scalability Requirements

System must:

* Handle thousands of files
* Support multiple professors and subjects
* Work across repeated runs without duplication

Implementation must:

* Skip already downloaded files
* Avoid duplicate uploads
* Support batch processing
* Be extendable for automation

---

## 🧱 Code Standards

* Use modular functions only

* No monolithic scripts

* Clear separation of concerns:

    * scraping
    * downloading
    * uploading
    * database operations

* Use production-grade libraries only

* Write clean, readable, maintainable code

---

## 🔁 Reliability

* Implement retry logic for network operations
* Handle failures gracefully
* Do NOT crash pipeline due to single error
* Ensure idempotency (safe re-runs)

---

## 🧾 Logging

* Log only meaningful events:

    * successful downloads/uploads
    * skipped files
    * failures

* Avoid unnecessary debug spam

---

## 🚀 Future Roadmap

1. Multi-professor automated scraping
2. Metadata enrichment (tags, categories)
3. FastAPI backend for data access
4. Search and filtering system
5. Frontend UI (Figma → React)
6. Deployment and scaling

---

## 🤖 Copilot Instructions

When generating or modifying code:

* Think like a senior backend engineer
* Prioritize scalability and maintainability
* Avoid shortcuts and hacks
* Follow all architecture and security rules
* Keep code modular and production-ready

---

## ❗ Absolute Rule

This system must evolve into a **real, scalable, production-ready startup product**, not a collection of scripts.
