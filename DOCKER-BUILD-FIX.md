# Florence Docker build fix

Default Dockerfile skips optional Real-ESRGAN wheel building. Core dependencies, ports, authentication and persistent mounts are unchanged.

## Run

Stop the old build with Ctrl+C. Back up existing data, logs and .env; preferably replace only Dockerfile in your existing project to retain Compose project identity and volumes.

```sh
docker compose --progress plain build
docker compose up -d
docker compose ps
docker compose logs --tail=100 odysseus
```

Default URL: http://localhost:7000 (or APP_PORT in .env). Do not run docker compose down -v.

## Optional Real-ESRGAN

```sh
docker compose -f docker-compose.yml -f docker-compose.realesrgan.yml up -d --build
```

This restores the original patched-wheel stage, with network and wheel-build time limits. It may still fail if dependencies are incompatible. The default build does not preinstall those wheels; local Real-ESRGAN installation may fail on Python 3.14.

Docker runtime build was not tested in the editing environment.
