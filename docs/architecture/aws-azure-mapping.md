# GreenGrid Energy - AWS to Azure Service Mapping

## Cloud Service Equivalents

| Requirement | AWS Service | Microsoft Azure Service |
|---|---|---|
| Virtual machine | Amazon EC2 | Azure Virtual Machines |
| Virtual network | Amazon VPC | Azure Virtual Network |
| Subnet | VPC Subnet | Azure VNet Subnet |
| Network security | Security Groups | Network Security Groups |
| Public IP | Elastic IP | Azure Public IP |
| Object storage | Amazon S3 | Azure Blob Storage |
| Block storage | Amazon EBS | Azure Managed Disks |
| Identity | IAM Roles | Azure Managed Identity with Azure RBAC |
| Infrastructure as Code | Terraform | Terraform |
| Configuration management | Ansible | Ansible |
| Container runtime | Docker | Docker |
| CI/CD | GitHub Actions | GitHub Actions |
| Metrics monitoring | Amazon CloudWatch | Azure Monitor |
| Logging | CloudWatch Logs | Azure Monitor Logs |
| Secrets management | AWS Secrets Manager | Azure Key Vault |
| Cost management | AWS Cost Explorer | Azure Cost Management |
| Audit logging | AWS CloudTrail | Azure Activity Log |

## Project Technology Selection

GreenGrid Energy uses Microsoft Azure as its primary cloud platform.

The application will use:

- Azure Virtual Machines
- Azure Virtual Network
- Azure Network Security Groups
- Azure Blob Storage
- Azure Managed Identity
- Terraform
- Ansible
- Docker
- GitHub Actions
- Prometheus
- Grafana

## Notes

The listed services provide broadly comparable capabilities but are not always identical.

Prometheus and Grafana will be self-hosted for this training project rather than using a fully managed monitoring platform.

Azure Key Vault and Azure Monitor are reference services in this mapping and are not automatically included in the minimum deployment.
