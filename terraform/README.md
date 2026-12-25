# Terraform: Azure infrastructure (Person 2, Israa Tareq Alawami, 5860)

This folder creates all the Azure infrastructure for CloudScale:

| Resource | Name | Configuration |
|---|---|---|
| Resource Group | `rg-cloudscale-israa` | Spain Central |
| Azure Container Registry | `acrcloudscaleisraa5860` | Basic SKU, admin user disabled |
| AKS cluster | `aks-cloudscale-israa` | 2 nodes, `Standard_D2s_v4`, system-assigned identity |
| Role assignment | AcrPull | AKS kubelet identity can pull from ACR (no image pull secrets) |

Every resource gets the tags `Project = "Final"` and `StudentName = "Israa Tareq Alawami"`.

## Files

| File | Purpose |
|---|---|
| `providers.tf` | Terraform version and azurerm provider |
| `variables.tf` | Names, region, node count, VM size, tags |
| `main.tf` | Resource Group, ACR, AKS, AcrPull role assignment |
| `outputs.tf` | `acr_login_server`, `acr_name`, `aks_cluster_name`, `resource_group_name` |
| `terraform.tfvars.example` | Template for the git-ignored `terraform.tfvars` (subscription id) |

## How to run

```powershell
cd terraform
copy terraform.tfvars.example terraform.tfvars   # then put your subscription id in it
az login
terraform init
terraform fmt
terraform validate
terraform plan
terraform apply          # about 6 minutes
az aks get-credentials --resource-group rg-cloudscale-israa --name aks-cloudscale-israa --overwrite-existing
kubectl get nodes        # 2 nodes, STATUS Ready
terraform destroy        # always, after testing / grading
```

## Outputs (handoff H1)

```
acr_login_server    = "acrcloudscaleisraa5860.azurecr.io"
acr_name            = "acrcloudscaleisraa5860"
aks_cluster_name    = "aks-cloudscale-israa"
resource_group_name = "rg-cloudscale-israa"
```

The names are fixed in `variables.tf`, so these values stay the same every time the infrastructure is recreated.

## Why some values differ from the handout

- **Region `spaincentral`:** the Azure for Students subscription has a policy that only allows
  Italy North, Belgium Central, Switzerland North, Spain Central and Poland Central.
- **VM size `Standard_D2s_v4` instead of `Standard_B2s`:** in all five allowed regions, `Standard_B2s`
  (and `B2s_v2`) is not offered or is marked `NotAvailableForSubscription` for this subscription.
  `Standard_D2s_v4` is the closest available 2-vCPU size with enough quota for 2 nodes (4 vCPUs).
- **Provider source `registry.opentofu.org/hashicorp/azurerm`:** `registry.terraform.io` blocks downloads
  from our country ("Content not available in your region"). The OpenTofu registry serves the same
  official HashiCorp azurerm provider, so we still use the normal `terraform` CLI.

## Cost control

AKS nodes are the main cost. The cluster is only created when needed (testing, screenshots, demo),
and `terraform destroy` is run right after. Between test and demo, `az aks stop` / `az aks start`
can pause the nodes without deleting anything.
