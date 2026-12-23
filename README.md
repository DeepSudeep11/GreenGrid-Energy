# GreenGrid Energy - Solar Farm Operations and Reliability Portal

## Project Overview

GreenGrid Energy is an integrated Cloud, DevOps, Infrastructure, SRE, AIOps, and FinOps mini capstone project.

The objective is to develop, deploy, monitor, secure, and operate a cloud-hosted Solar Farm Operations Portal.

## Cloud Platform

Microsoft Azure

## Development Environment

Ubuntu 22.04.5 LTS

## Technology Stack

- Cloud: Microsoft Azure
- Infrastructure as Code: Terraform
- Configuration Management: Ansible
- Backend: Python Flask
- Frontend: HTML, CSS, JavaScript
- Containerization: Docker
- Version Control: Git and GitHub
- CI/CD: GitHub Actions
- Monitoring: Prometheus and Grafana
- System Monitoring: Node Exporter
- AIOps: Microsoft Copilot
- ITSM: ITIL Practices

## Application Requirements

The portal displays operational information for three solar facilities:

| Solar Facility | Generation | Target | Status |
|---|---|---|---|
| Coimbatore Solar Park | 480 kW | 500 kW | Operational |
| Madurai Solar Park | 210 kW | 350 kW | Warning |
| Tirunelveli Solar Park | 0 kW | 400 kW | Offline |

### Dashboard Summary

- Total Facilities: 3
- Total Generation: 690 kW
- Offline Facilities: 1

## Project Implementation Phases

1. Infrastructure Planning and Design
2. Terraform Cloud Infrastructure Provisioning
3. Ansible Configuration Management
4. Application Development and Git
5. Docker and CI/CD
6. Monitoring and Observability
7. Security and Production Readiness
8. Incident Simulation and Recovery
9. AIOps
10. FinOps
11. ITIL Service Management
12. Final Documentation and Demonstration

## Mandatory Incident

Incident ID: INC-001

Scenario: Solar Operations Portal becomes unavailable following an application release.

The project demonstrates incident detection, investigation, approval, rollback, recovery verification, and root cause analysis.

## Project Status

Environment preparation in progress.

## Security

Do not commit credentials, private keys, access tokens, or Terraform state files to this repository.

## Documentation

Detailed deployment, testing, monitoring, recovery, and operational instructions will be added as implementation progresses.
