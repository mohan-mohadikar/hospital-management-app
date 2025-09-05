# Use a slim python image
FROM python:3.11-slim

# set working dir
WORKDIR /app

# system deps for psycopg2 and build tools
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# copy poetry files
COPY pyproject.toml poetry.lock* /app/

# install poetry
ENV POETRY_HOME="/opt/poetry"
ENV PATH="$POETRY_HOME/bin:$PATH"
RUN python -c "import sys, subprocess; subprocess.run(['curl','-sSL','https://install.python-poetry.org','|','python3'], check=False)"

# install deps using poetry (install into venv disabled so binaries are in container)
RUN python -m pip install --upgrade pip
RUN pip install poetry
RUN poetry config virtualenvs.create false \
  && poetry install --no-interaction --no-ansi --no-root

# copy app
COPY . /app

# expose port
EXPOSE 5000

ENV FLASK_APP=app:create_app
ENV FLASK_ENV=production

# migrations and waiting for DB are handled in entrypoint
COPY ./docker-entrypoint.sh /app/docker-entrypoint.sh
RUN chmod +x /app/docker-entrypoint.sh

ENTRYPOINT ["/app/docker-entrypoint.sh"]
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:create_app()"]