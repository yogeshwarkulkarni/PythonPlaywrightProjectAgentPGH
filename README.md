## Overview

An AI-powered QA automation project where agents do the testing work end to end: a **Test Plan Agent** explores the web app using Playwright MCP and generates a detailed test plan (`test_plan.md`).
A **Playwright Script Agent** then converts that test plan into an executable Python Playwright + pytest automation suite (page objects, fixtures, test data, and a coverage report) in `playwright_tests/`.

### Project Setup

To get started, run the following command from the project root directory:

```bash
python3 setup_project.py
```

This will automatically install all required dependencies, Python packages, libraries, and Playwright browser components.

### Next Steps

1. **Configure environment variables:** Add your API key and model name to the `.env` file.

2. **Generate the test plan:**
   ```bash
   .venv/bin/python main.py
   ```

3. **Generate Playwright automation scripts:**
   ```bash
   .venv/bin/python agents/create_playwright_scripts_agent.py
   ```

4. **Execute the Playwright tests:**
   ```bash
   cd playwright_tests && ../.venv/bin/python -m pytest
   ```
