# Book API on Docker and Kubernetes

A small FastAPI and MySQL CRUD service developed through a Docker exercise and a Kubernetes deployment exercise, with separate records of the two phases.

## What it does

- Demonstrates two container images for a small weather endpoint and a separate, persistent book API.
- The FastAPI API implements create, list, get, update, and delete operations. Its MySQL database persists records through a named volume in Compose.
- Kubernetes manifests configure independent API and MySQL deployments, service discovery, application settings, and a persistent volume claim.
- Includes a small introductory manifest and reports documenting the container and cluster runs.

## Repository contents

- `phase-1/part3/` — A small weather endpoint with standard and optimized Dockerfiles.
- `phase-1/part4/` — The book API with MySQL and Docker Compose.
- `phase-2/Phase1/` — Application snapshot carried into phase 2.
- `phase-2/Kubernetes/` — API and MySQL deployments, services, config map, and persistent storage.
- `phase-2/cc_hw2_ph2_intro_kuber.yaml` — Introductory Kubernetes workload.

## Run or reproduce

For phase 1, use Docker and run `docker compose up --build` inside `phase-1/part4`, then query the exposed `/books` endpoint. For phase 2, build the image from `phase-2/Phase1`, make it available in your local cluster under the name used by the manifest, review storage and database settings, then run `kubectl apply -f phase-2/Kubernetes`.

## Notes

Use a disposable local environment and sample records. Each phase folder also contains its experiment report.
