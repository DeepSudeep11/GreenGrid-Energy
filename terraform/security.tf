resource "azurerm_network_security_group" "greengrid" {
  name                = "greengrid-nsg"
  location            = var.location
  resource_group_name = data.azurerm_resource_group.existing.name

  security_rule {
    name                       = "Allow-SSH-Admin"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = var.admin_source_ip
    destination_address_prefix = "*"
  }

  tags = local.common_tags
}

resource "azurerm_subnet_network_security_group_association" "greengrid" {
  subnet_id                 = azurerm_subnet.greengrid.id
  network_security_group_id = azurerm_network_security_group.greengrid.id
}
