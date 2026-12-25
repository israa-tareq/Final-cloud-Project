terraform {
  required_version = ">= 1.5.0"

  required_providers {
    azurerm = {
      source  = "registry.opentofu.org/hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}

provider "azurerm" {
  features {}

  # azurerm 4.x needs the subscription id. It comes from terraform.tfvars
  # (git-ignored), or from the ARM_SUBSCRIPTION_ID environment variable.
  subscription_id = var.subscription_id
}
