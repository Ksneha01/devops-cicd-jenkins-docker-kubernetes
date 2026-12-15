terraform {
  required_version = ">= 1.5.0"

  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "2.38.0"
    }
  }
}

provider "kubernetes" {
  config_path    = "~/.kube/config"
  config_context = "kind-devops-lab"
}

resource "kubernetes_config_map_v1" "devops_project" {
  metadata {
    name      = "devops-project-config"
    namespace = "devops-demo"
  }

  data = {
    application = "DevOps CI/CD Demo"
    environment = "local-kind"
    managed_by  = "Terraform"
  }
}

output "config_map_name" {
  value = kubernetes_config_map_v1.devops_project.metadata[0].name
}
