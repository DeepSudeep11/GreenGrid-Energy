resource "azurerm_virtual_network" "greengrid" {
  name                = "greengrid-vnet"
  location            = var.location
  resource_group_name = data.azurerm_resource_group.existing.name
  address_space       = var.vnet_address_space

  tags = local.common_tags
}

resource "azurerm_subnet" "greengrid" {
  name                 = "greengrid-subnet"
  resource_group_name  = data.azurerm_resource_group.existing.name
  virtual_network_name = azurerm_virtual_network.greengrid.name
  address_prefixes     = var.subnet_address_prefixes
}
