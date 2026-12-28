# Final-cloud-Project
End-to-End CI/CD Pipeline with Docker, ACR, Terraform, AKS &amp; GitHub Actions
# CloudScale: End-to-End CI/CD Pipeline on Azure

A final project for the Cloud Computing & DevOps Engineering course. A small Flask web app is packaged with Docker, stored in Azure Container Registry (ACR) and deployed to Azure Kubernetes Service (AKS). The infrastructure is created with Terraform, and GitHub Actions runs the pipeline.

## Architecture

```mermaid
flowchart LR
    A[Push to main] --> B[Build and test image]
    B --> C[Push image to ACR]
    C --> D[Deploy to AKS]
    D --> E[LoadBalancer, port 80]
    T[Terraform] -. creates .-> C
    T -. creates .-> D
```

## Tech stack

- **Application:** Python 3.11, Flask, Gunicorn
- **Containerization:** Docker
- **Cloud:** Azure (ACR, AKS)
- **Infrastructure as Code:** Terraform
- **CI/CD:** GitHub Actions

## Repository structure

```
.
├── .github/workflows/ci-cd.yml   # CI/CD pipeline
├── k8s/
│   ├── deployment.yaml           # 3 replicas with health probes
│   └── service.yaml              # LoadBalancer service (80 -> 5000)
├── terraform/                    # Azure infrastructure (see its README)
├── app.py                        # Flask application
├── requirements.txt              # Python dependencies
└── Dockerfile                    # Container image definition
```

## Application endpoints

| Endpoint  | Description                                              |
|-----------|----------------------------------------------------------|
| `/`       | Project landing page                                     |
| `/health` | Returns `{"status": "ok"}`; used by CI and Kubernetes    |

## Run locally

With Docker:

```bash
docker build -t cloudscale-app .
docker run -p 5000:5000 cloudscale-app
```

Then open http://localhost:5000.

## Deploy to Azure

1. Create the infrastructure by following [terraform/README.md](terraform/README.md).
2. Add a repository secret named `AZURE_CREDENTIALS` containing the JSON credentials of an Azure service principal that can push to ACR and deploy to AKS.
3. Push or merge to `main`.
4. Get the public address:

```bash
az aks get-credentials --resource-group rg-cloudscale-israa --name aks-cloudscale-israa
kubectl get service cloudscale-web-svc
```

Open the `EXTERNAL-IP` in your browser.

The image is always tagged `latest`, so running pods may not pick up a new build on their own. To load it, run:

```bash
kubectl rollout restart deployment/cloudscale-web
```

## CI/CD pipeline

| Job              | What it does                                  | When it runs                                  |
|------------------|-----------------------------------------------|-----------------------------------------------|
| `build-and-test` | Builds the image and checks `/health`         | Pushes to `main` and team branches, PRs to `main` |
| `push-to-acr`    | Builds and pushes the image to ACR            | Pushes to `main`                              |
| `deploy`         | Applies the Kubernetes manifests to AKS       | After `push-to-acr` succeeds                  |

## Cleanup

AKS nodes cost money while running. When you're done:

```bash
cd terraform
terraform destroy
```

## Team

| Name                        | ID   | Contribution                          |
|-----------------------------|------|---------------------------------------|
| Ahlam Mohammad Almansouri   | 4974 | Web app, Dockerfile, CI and ACR push  |
| Israa Tareq Alawami         | 5860 | Terraform infrastructure              |
| Saja Emad Elmansouri        | 5211 | Kubernetes manifests and deployment   |