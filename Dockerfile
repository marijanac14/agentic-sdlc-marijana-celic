FROM python:3.12-slim

WORKDIR /app

# Make the src/ layout importable so `python -m mars_rover` works in the container
ENV PYTHONPATH=/app/src

# Dependencies first for layer caching (at minimum pytest to run the tests)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Source and tests
COPY src/ src/
COPY tests/ tests/

# Run the test suite by default
CMD ["pytest", "tests/", "-v", "--tb=short"]
