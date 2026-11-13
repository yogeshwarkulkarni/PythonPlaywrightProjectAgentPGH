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
