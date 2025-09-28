# syntax=docker/dockerfile:1

FROM python:3.13-slim AS base
WORKDIR /app

# Builder stage: install dependencies in a venv
FROM base AS builder

# Copy only requirements.txt first for better caching. If requirements.txt does not exist, this step will fail; you should add it.
COPY --link requirements.txt ./

# Create virtual environment and install dependencies
RUN --mount=type=cache,target=/root/.cache/pip \
    python -m venv .venv && \
    .venv/bin/pip install --upgrade pip && \
    .venv/bin/pip install -r requirements.txt

# Copy the rest of the application code
COPY --link . .

# Final stage: minimal runtime image
FROM base AS final

# Create a non-root user
RUN useradd -m appuser
USER appuser

WORKDIR /app

# Copy the virtual environment from builder
COPY --from=builder /app/.venv /app/.venv
# Copy the application code from builder
COPY --from=builder /app /app

# Set PATH to use the venv
ENV PATH="/app/.venv/bin:$PATH"

# Expose port 8000 for Django
EXPOSE 8000

# Default command: run Django app using manage.py
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
