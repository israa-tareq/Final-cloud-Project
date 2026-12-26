variable "subscription_id" {
  description = "Azure subscription id (set in terraform.tfvars, never committed)"
  type        = string
}

variable "location" {
  description = "Azure region. Azure for Students only allows a few regions."
  type        = string
  default     = "spaincentral"
}

variable "resource_group_name" {
  description = "Resource group name (must include our name)"
  type        = string
  default     = "rg-cloudscale-israa"
}

variable "acr_name" {
  description = "ACR name: globally unique, lowercase letters and numbers only, 5-50 chars"
  type        = string
  default     = "acrcloudscaleisraa5860"
}

variable "aks_cluster_name" {
  description = "AKS cluster name"
  type        = string
  default     = "aks-cloudscale-israa"
}

variable "node_count" {
  description = "Number of AKS worker nodes"
  type        = number
  default     = 2
}

variable "node_vm_size" {
  description = "VM size of the AKS nodes. Standard_B2s is not offered to Azure for Students in the allowed regions, so we use D2s_v4 (2 vCPU)"
  type        = string
  default     = "Standard_D2s_v4"
}

variable "tags" {
  description = "Tags applied to every resource"
  type        = map(string)
  default = {
    Project     = "Final"
    StudentName = "Israa Tareq Alawami"
  }
}
