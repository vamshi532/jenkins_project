# Automated CI Pipeline for a Web Application using Jenkins (Flask + Pytest)

This project demonstrates a Continuous Integration (CI) pipeline built with Jenkins for a simple Python Flask web application.
The pipeline automatically triggers on code changes in GitHub and runs stages: checkout → install → lint → test → build → archive.

## Tech Stack
- Python 3.10+ (Flask)
- Pytest (unit tests)
- Jenkins (CI)
- GitHub (source control)

## How Pipeline Works
1. Code Checkout
2. Dependency Installation
3. Static Analysis
4. Unit Testing
5. Build & Package
6. Post-Build Actions

See the Jenkinsfile for full pipeline stages.
