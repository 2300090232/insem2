# Medical Appointment System (Kubernetes + Helm)

This repository contains a minimal **full-stack Medical Appointment System** (demo) with:
- **Backend**: FastAPI (Python) exposing a simple appointments API.
- **Frontend**: Static HTML/JS served by nginx.
- **Dockerfiles** for frontend and backend.
- **Helm chart** to deploy frontend, backend, and optional Postgres (Bitnami).
- **GitHub Actions** workflow templates to build and push container images and optionally deploy with `kubectl`/`helm`.

> This is a demo template. Replace images, domain names, and secrets before production use.

## Quick local test (with Docker)

Build images locally:
```bash
# from repo root
docker build -t YOUR_REGISTRY/medapp-backend:1.0 -f backend/Dockerfile backend
docker build -t YOUR_REGISTRY/medapp-frontend:1.0 -f frontend/Dockerfile frontend
```

Run backend:
```bash
docker run -p 8000:8000 YOUR_REGISTRY/medapp-backend:1.0
```

Run frontend:
```bash
docker run -p 8080:80 YOUR_REGISTRY/medapp-frontend:1.0
# Open http://localhost:8080
```

## Deploy to Kubernetes with Helm

1. Set image names in `medical-chart/values.yaml`.
2. (Optional) Install ingress-nginx and cert-manager if you want TLS.
3. Install using Helm:
```bash
helm install medapp ./medical-chart -n med --create-namespace
```

## Create GitHub repo and push

```bash
git init
git add .
git commit -m "Initial commit - medical appointment system"
# create repo on GitHub (use gh CLI or the web)
gh repo create YOUR_USER/medical-appointment-system --public --source=. --remote=origin --push
```

## Notes

- The GitHub Actions workflows include placeholders for secrets (DOCKERHUB_USERNAME, DOCKERHUB_TOKEN, KUBECONFIG, etc).
- For production, use managed DBs, secure secrets, and proper CI/CD practices.
