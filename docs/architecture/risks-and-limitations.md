# GreenGrid Energy - Architecture Risks and Limitations

## 1. Project Overview

GreenGrid Energy is a cloud-hosted Solar Farm Operations and Reliability Portal deployed on Microsoft Azure.

The architecture prioritizes low cost, security, automation, monitoring, and recovery.

## 2. Proposed Infrastructure

- Cloud Platform: Microsoft Azure
- Resource Group: RG-Birlasoft11
- Region: Central India
- Virtual Machine: Standard_B2s
- Operating System: Ubuntu 22.04 LTS
- CPU: 2 vCPUs
- RAM: 4 GiB
- OS Disk: 32 GiB Standard SSD
- Infrastructure Provisioning: Terraform
- Configuration Management: Ansible
- Application: Python Flask
- Containerization: Docker
- CI/CD: GitHub Actions
- Monitoring: Prometheus, Grafana and Node Exporter
- Storage: Azure Blob Storage

## 3. Architecture Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Single VM failure | Application unavailable | Backup and rollback procedures |
| Limited memory | Application or monitoring instability | Monitor memory and optimize containers |
| CPU credit exhaustion | Reduced performance | Monitor CPU credits and utilization |
| Unauthorized network access | Security exposure | Restrictive NSG rules |
| Application deployment failure | Portal outage | Automated tests and rollback |
| Data loss | Loss of application or configuration files | Versioned artifacts and backups |
| Excessive cloud permissions | Security risk | Least-privilege access |
| Unnecessary cloud costs | Increased expenditure | Utilization monitoring and approved cleanup |
| Monitoring hosted on application VM | Monitoring unavailable during VM failure | Document limitation and use external checks where feasible |

## 4. Architecture Limitations

1. The solution uses a single virtual machine.
2. High availability is not implemented.
3. Cross-region disaster recovery is not implemented.
4. Monitoring services share resources with the application.
5. Solar facility information is synthetic.
6. No database is required.
7. The application does not integrate with physical solar equipment.
8. The solution is designed for a controlled training environment.

## 5. Recovery Strategy

- Maintain versioned Docker images.
- Preserve application configuration backups.
- Maintain deployment and rollback scripts.
- Monitor application health.
- Generate alerts for application failures.
- Obtain human approval before remediation.
- Verify application health after recovery.

## 6. Cost Optimization Strategy

- Use one Standard_B2s virtual machine.
- Use Standard SSD storage.
- Use Standard LRS Blob Storage.
- Avoid unnecessary managed services.
- Monitor CPU and memory utilization.
- Deallocate the VM when not required.
- Remove project-owned resources after approval.

## 7. Production Readiness

This architecture is intended for a training environment.

Before production use, review:

- High availability
- Disaster recovery
- HTTPS and certificate management
- Network isolation
- Centralized monitoring
- Backup retention
- Security hardening
- Scalability
- Cost governance
