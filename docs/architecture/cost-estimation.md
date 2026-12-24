# GreenGrid Energy - Azure Infrastructure Cost Estimation

## 1. Project Information

- Project: GreenGrid Energy
- Cloud Platform: Microsoft Azure
- Region: Central India
- Resource Group: RG-Birlasoft11
- Environment: Training
- Cost Strategy: Low-cost single-VM architecture

## 2. Planned Resources

| Resource | Configuration | Estimated Cost |
|---|---|---|
| Virtual Machine | Standard_B2s, Ubuntu 22.04 | Pending pricing verification |
| OS Disk | 32 GiB Standard SSD | Pending pricing verification |
| Public IP | Standard IPv4 | Pending pricing verification |
| Virtual Network | Basic VNet | No separate basic VNet hourly charge |
| Subnet | Single subnet | No separate basic subnet charge |
| Network Security Group | Standard NSG | No separate basic NSG charge |
| Blob Storage | Standard LRS | Pending usage and pricing verification |
| Managed Identity | System-assigned | No separate managed identity charge |
| Prometheus | Self-hosted | Uses VM resources |
| Grafana | Self-hosted | Uses VM resources |

## 3. Cost Calculation

### Eight-Hour Project Estimate

VM Compute Cost = VM Hourly Rate x 8

Public IP Cost = Public IP Hourly Rate x 8

Storage Cost = Applicable Storage Rate x Storage Usage

Total Cost = VM Compute + Disk + Public IP + Blob Storage + Applicable Network Charges

### Monthly Estimate

VM Compute Cost = VM Hourly Rate x 730

Public IP Cost = Public IP Hourly Rate x 730

Monthly estimates assume continuous deployment for approximately 730 hours.

## 4. Cost Optimization

1. Use one Standard_B2s virtual machine.
2. Use a Standard SSD OS disk.
3. Use Standard LRS Blob Storage.
4. Avoid unnecessary load balancers.
5. Avoid Kubernetes for this small workload.
6. Monitor CPU and memory utilization.
7. Deallocate the VM when not required.
8. Delete project-owned resources after approval.

## 5. Cost Limitations

- Official Azure prices have not yet been recorded.
- Training credits and billing discounts are unknown.
- Regional capacity and SKU restrictions remain subject to verification.
- Deallocating the VM does not eliminate all storage and networking charges.
- Actual billing may differ from pricing estimates.

## 6. Pricing Reference

Official Microsoft Azure Pricing Calculator:

https://azure.microsoft.com/en-in/pricing/calculator/

## 7. Status

Cost estimation document created.

Final monetary estimates remain pending official pricing verification.
