#!/usr/bin/env bash
set -euo pipefail

echo "Review evidence/tf-outputs.json and obtain human approval before destroying resources."
read -r -p "Type DESTROY to tear down Terraform-managed Azure resources: " confirm
if [ "$confirm" = "DESTROY" ]; then
  terraform -chdir=terraform destroy -auto-approve
fi