FROM ghcr.io/astral-sh/uv:python3.11-bookworm-slim

WORKDIR /app

COPY pyproject.toml uv.lock .python-version ./

RUN uv sync --frozen --no-install-project

COPY main.py README.md ./
COPY src ./src

# Run the application
CMD ["uv", "run", "main.py"]
