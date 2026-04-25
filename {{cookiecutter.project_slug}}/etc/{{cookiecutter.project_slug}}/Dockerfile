ARG REPOSITORY_URL=""
FROM ${REPOSITORY_URL}{{ cookiecutter.docker_base_image }}

RUN apt-get update \
    && apt-get install --no-install-recommends -y \
        # deps for building python deps
        build-essential

ENV LD_LIBRARY_PATH="$LD_LIBRARY_PATH:/usr/local/lib" \
    PYTHONUNBUFFERED=1 \
    LC_ALL=C \
    PYTHONPATH="$PYTHONPATH:/app"

WORKDIR /app/

# Install Poetry
RUN pip install pip==24.0 poetry~=1.8.2 \
    && poetry config virtualenvs.create false


# Copy poetry.lock* in case it doesn't exist in the repo
COPY ./src/pyproject.toml ./src/poetry.lock* /app/

COPY ./vendors /vendors

RUN poetry install --no-interaction --no-ansi --no-root && rm -rf ~/.cache/pypoetry/

COPY ./src /app

RUN useradd -ms /bin/bash deps
USER deps

CMD ["python", "{{ cookiecutter.pkg_name }}", "listen"]
