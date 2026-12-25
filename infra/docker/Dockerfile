# syntax=docker/dockerfile:1

FROM python:3.11-slim-bookworm AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    VENV_PATH="/opt/venv"

WORKDIR /build

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc \
    && rm -rf /var/lib/apt/lists/*

RUN python -m venv "${VENV_PATH}"
ENV PATH="${VENV_PATH}/bin:${PATH}"

# 1. Install third-party dependencies first to maximize Docker layer caching
COPY pyproject.toml ./
RUN --mount=type=cache,target=/root/.cache/pip \
    mkdir -p src && touch src/__init__.py \
    && pip install --upgrade pip \
    && pip install . \
    && rm -rf src

# 2. Install the actual application package and console script (`discord-bot`)
COPY src/ ./src/
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --no-deps .


FROM python:3.11-slim-bookworm AS runtime

ARG IMAGE_SOURCE="https://github.com/Freeman7732/discord-bot"
ARG IMAGE_REVISION="dev"
ARG IMAGE_VERSION="0.1.0"

LABEL org.opencontainers.image.source="${IMAGE_SOURCE}" \
      org.opencontainers.image.revision="${IMAGE_REVISION}" \
      org.opencontainers.image.version="${IMAGE_VERSION}"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    VENV_PATH="/opt/venv" \
    PATH="/opt/venv/bin:${PATH}"

# Runtime OS packages required by discord.py[voice] and yt-dlp
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        ffmpeg \
        libopus0 \
    && rm -rf /var/lib/apt/lists/*

# Dedicated non-root user
RUN groupadd --gid 10001 appgroup \
    && useradd --uid 10001 --gid 10001 --shell /usr/sbin/nologin --create-home appuser

WORKDIR /app

COPY --from=builder --chown=10001:10001 /opt/venv /opt/venv
# Keep src/ in /app/src for legacy relative cog discovery until full refactor
COPY --chown=10001:10001 src/ ./src/
# Uncomment once Alembic is initialized:
# COPY --chown=10001:10001 alembic.ini ./
# COPY --chown=10001:10001 alembic/ ./alembic/

USER 10001:10001

# Enable once internal /healthz endpoint is added to src/bot/main.py:
# EXPOSE 8080
# HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
#   CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/healthz', timeout=3)" || exit 1

CMD ["discord-bot"]