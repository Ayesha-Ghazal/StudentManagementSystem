terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

variable "network_name" {
  description = "Docker network for the student application"
  type        = string
  default     = "student-management-network"
}

variable "volume_name" {
  description = "Docker volume for SQL Server data"
  type        = string
  default     = "student-management-sql-data"
}

resource "docker_network" "student_network" {
  name = var.network_name
}

resource "docker_volume" "student_data" {
  name = var.volume_name
}

output "docker_network_name" {
  value = docker_network.student_network.name
}

output "sql_data_volume_name" {
  value = docker_volume.student_data.name
}
