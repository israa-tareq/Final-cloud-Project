output "resource_group_name" {
  description = "Resource group name (needed by the CD job)"
  value       = azurerm_resource_group.rg.name
}

output "acr_login_server" {
  description = "ACR login server, e.g. acrcloudscaleisraa5860.azurecr.io"
  value       = azurerm_container_registry.acr.login_server
}

output "acr_name" {
  description = "ACR name (used by az acr login)"
  value       = azurerm_container_registry.acr.name
}

output "aks_cluster_name" {
  description = "AKS cluster name (needed by the CD job)"
  value       = azurerm_kubernetes_cluster.aks.name
}
