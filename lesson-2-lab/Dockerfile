# syntax=docker/dockerfile:1

# Runtime image: the script needs only the Python standard library.
FROM python:3.13-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

RUN useradd --create-home --uid 1000 lab
WORKDIR /app
COPY pyproject.toml ./
COPY src ./src
# Make the code readable by any user id, whatever the file modes on the host.
RUN chmod -R a+rX /app

USER lab
ENTRYPOINT ["python", "-m", "evidence"]
CMD ["--input", "/lab/customers.csv", "--output", "/app/output/evidence.md"]

# Development image: adds the test and lint tools and the tests.
FROM runtime AS dev

USER root
COPY requirements-dev.txt ./
RUN pip install -r requirements-dev.txt
COPY tests ./tests
RUN chmod -R a+rX /app

# Caches go to /tmp so the tools work under any user id, including `make format`.
ENV RUFF_CACHE_DIR=/tmp/ruff-cache \
    PYTEST_ADDOPTS="-p no:cacheprovider"

USER lab
ENTRYPOINT []
CMD ["pytest"]
