# Project Rules

## Stack
- Python 3.14
- Selenium
- Pytest
- Requests for API testing
- python-dotenv
- webdriver-manager

## Code Style
- Follow PEP8
- Use type hints whenever possible
- Prefer explicit waits over sleep
- Use Page Object Model for UI tests

## Test Organization
- tests/ui
- tests/api
- pages/
- core/
- core/driver_factory.py
- core/config.py
- utils/
- pytest.ini

## API Testing
- Validate status codes
- Validate response body schema
- Use fixtures for authentication tokens

## Selenium Guidelines
- Never use time.sleep()
- Always use WebDriverWait
- Use CSS selectors instead of XPath when possible

## Output Expectations
- Generate clean, production-ready code
- Avoid unnecessary comments
- Prioritize readability and maintainability
