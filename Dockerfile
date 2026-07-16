FROM python:3.14-slim
LABEL authors="garca4z"

RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY pyproject.toml .

RUN pip install uv

RUN uv pip install -r pyproject.toml --system

RUN playwright install --with-deps

COPY . .

CMD ["python", "main.py"]