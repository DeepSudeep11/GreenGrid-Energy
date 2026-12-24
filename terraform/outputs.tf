output "resource_group_name" {
  description = "Existing Azure resource group name"
  value       = data.azurerm_resource_group.existing.name
}

output "resource_group_location" {
  description = "Existing Azure resource group location"
  value       = data.azurerm_resource_group.existing.location
}

output "vnet_name" {
  description = "GreenGrid virtual network name"
  value       = azurerm_virtual_network.greengrid.name
}

output "subnet_id" {
  description = "GreenGrid application subnet ID"
  value       = azurerm_subnet.greengrid.id
}

output "nsg_name" {
  description = "GreenGrid Network Security Group name"
  value       = azurerm_network_security_group.greengrid.name
}

output "vm_name" {
  description = "Azure Linux VM name"
  value       = azurerm_linux_virtual_machine.greengrid.name
}

output "vm_public_ip" {
  description = "Public IP address of the GreenGrid VM"
  value       = azurerm_public_ip.greengrid_vm.ip_address
}

output "vm_identity_principal_id" {
  description = "System-assigned managed identity principal ID"
  value       = azurerm_linux_virtual_machine.greengrid.identity[0].principal_id
}

output "storage_account_name" {
  description = "Storage account for artifacts and recovery backups"
  value       = azurerm_storage_account.greengrid.name
}