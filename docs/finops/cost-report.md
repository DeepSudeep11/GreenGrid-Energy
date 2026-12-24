# FinOps Cost & Cleanup Report

| Resource | Estimated Cost | Utilization | Recommendation | Approval Status |
| :--- | :--- | :--- | :--- | :--- |
| `greengrid-portal-vm` (`Standard_B1s`) | Estimate via Azure Pricing Calculator | Low (Training) | Deallocate after demo | Pending Approval |
| `greengridparticipant11` (Storage LRS) | Estimate via Azure Pricing Calculator | Low | Retain artifacts during review | Pending Approval |
| `greengrid-vnet` / `greengrid-subnet` / `greengrid-nsg` | $0 (network base) | Active | Clean up via `scripts/cleanup.sh` | Pending Approval |