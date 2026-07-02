# sample-app-one

A minimal FastAPI "hello world" 3rd-party app that reads FHIR **through the stack
wrapper** (never HAPI directly). On startup it self-registers with the wrapper; its
root page renders patients fetched via the wrapper to prove end-to-end connectivity.

## Routes
- `GET /healthz` — liveness
- `GET /` — renders patients fetched from `WRAPPER_URL/patients`

## Env (injected by the operator)
- `APP_NAME`, `APP_HOST`, `WRAPPER_URL` (defaults to `http://cogstack-wrapper`)

## Build & run
```sh
docker build --platform linux/amd64 -t ghcr.io/cogstack-demo/sample-app-one:latest .
docker push ghcr.io/cogstack-demo/sample-app-one:latest
docker run -p 8080:8080 ghcr.io/cogstack-demo/sample-app-one:latest   # GET /healthz
```

Installed by the operator from `cogstack-app.yaml` (catalog install, or dev-by-URL).
No in-repo k8s manifests — the operator renders them.
