terraform {
  required_version = ">= 1.6"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}
provider "azurerm" {
  features {}
}
variable "github_repository" {
  type = string
}
variable "resource_group_name" {
  type = string
}
variable "location" {
  type = string
}
variable "container_scope" {
  type = string
}
resource "azurerm_user_assigned_identity" "workload" {
  name                = "id-reference-github-reader"
  resource_group_name = var.resource_group_name
  location            = var.location
}
resource "azurerm_federated_identity_credential" "github" {
  name                = "github-production"
  resource_group_name = var.resource_group_name
  parent_id           = azurerm_user_assigned_identity.workload.id
  audience            = ["api://AzureADTokenExchange"]
  issuer              = "https://token.actions.githubusercontent.com"
  subject             = "repo:${var.github_repository}:environment:production"
}
resource "azurerm_role_assignment" "read" {
  scope                = var.container_scope
  role_definition_name = "Storage Blob Data Reader"
  principal_id         = azurerm_user_assigned_identity.workload.principal_id
}
