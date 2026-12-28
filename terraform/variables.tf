variable "resource_group_name" {
  description = "Existing Azure resource group"
  type        = string
  default     = "RG-Birlasoft11"
}

variable "location" {
  description = "Azure deployment region"
  type        = string
  default     = "centralindia"
}

variable "project_name" {
  description = "Project name used for tagging"
  type        = string
  default     = "GreenGrid-Energy"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "Training"
}

variable "vm_size" {
  description = "Azure virtual machine size"
  type        = string
  default     = "Standard_B2ls_v2"
}

variable "vnet_address_space" {
  description = "Virtual network address space"
  type        = list(string)
  default     = ["10.10.0.0/16"]
}

variable "subnet_address_prefixes" {
  description = "Application subnet address prefixes"
  type        = list(string)
  default     = ["10.10.1.0/24"]
}

variable "storage_account_name" {
  description = "Globally unique Azure storage account name"
  type        = string
  default     = "greengridparticipant11"
}

variable "admin_username" {
  description = "Administrator username for the Azure VM"
  type        = string
  default     = "azureuser"
}

variable "admin_source_ip" {
  description = "Approved public IPv4 CIDR for SSH access"
  type        = string
  sensitive   = true
}

variable "ssh_public_key_path" {
  description = "Path to the SSH public key used for VM access"
  type        = string
  default     = "~/.ssh/id_rsa.pub"
}