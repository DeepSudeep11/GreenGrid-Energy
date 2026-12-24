# GreenGrid Energy - Azure Resource Inventory

## 1. Project Information

- Project: GreenGrid Energy
- Cloud Platform: Microsoft Azure
- Resource Group: RG-Birlasoft11
- Region: centralindia
- Environment: Training
- Infrastructure Management: Terraform

## 2. Planned Azure Resources

| Resource Type | Resource Name | Configuration | Purpose |
|---|---|---|---|
| Resource Group | RG-Birlasoft11 | Existing | Training resource group |
| Virtual Network | greengrid-vnet | 10.10.0.0/16 | Private networking |
| Subnet | greengrid-subnet | 10.10.1.0/24 | VM subnet |
| Network Security Group | greengrid-nsg | Restricted inbound access | Network security |
| Virtual Machine | greengrid-vm | Standard_B2s, Ubuntu 22.04 | Application hosting |
| Network Interface | greengrid-nic | Dynamic private IP | VM connectivity |
| Public IP | greengrid-public-ip | Standard IPv4 | Approved external access |
| OS Disk | VM-managed disk | 32 GiB Standard SSD | Operating system |
| Storage Account | greengridsudeep11 | Standard LRS | Backup storage |
| Blob Container | greengrid-backups | Private | Recovery files |
| Managed Identity | System-assigned | VM identity | Azure authentication |

## 3. Network Configuration

- VNet CIDR: 10.10.0.0/16
- Subnet CIDR: 10.10.1.0/24
- SSH: Port 22, administrator public IPv4 /32 only
- HTTP: Port 80, public demonstration access if approved
- HTTPS: Port 443, when TLS is configured
- Flask: Port 5000, internal only
- Grafana: Port 3000, internal only
- Prometheus: Port 9090, internal only
- Node Exporter: Port 9100, internal only

## 4. Resource Tags

- Project: GreenGrid-Energy
- Team: GreenGrid-Team
- Environment: Training
- ManagedBy: Terraform
- Owner: DeepSudeep11

## 5. Cost Optimization

- Single Standard_B2s VM
- Standard SSD OS disk
- Standard LRS Blob Storage
- Self-hosted monitoring
- No load balancer
- No Kubernetes cluster
- Approved resource cleanup after demonstration

## 6. Current Status

All listed project resources are planned.

The existing resource group is not managed by this project's Terraform configuration.

Terraform provisioning has not started.

## 7. Security Notes

- Do not expose monitoring ports publicly.
- Do not commit credentials or Terraform state.
- Restrict SSH access to the approved administrator IP.
- Use approved Azure identities and role assignments.
- Obtain approval before modifying or deleting cloud resources.
