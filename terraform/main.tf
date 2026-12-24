data "azurerm_resource_group" "existing" {
  name = var.resource_group_name
}

locals {
  common_tags = {
    Project     = var.project_name
    Team        = "GreenGrid-Team"
    Environment = var.environment
    ManagedBy   = "Terraform"
    Owner       = "participant11"
  }
}
