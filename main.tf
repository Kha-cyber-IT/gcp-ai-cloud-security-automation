terraform {
  required_providers {
    google = {
      source = "hashicorp/google"
    }
  }
}

provider "google" {
  project = "kkgcplabs01-047"
  region  = "us-central1"
}

resource "google_compute_network" "security_vpc" {
  name                    = "security-vpc"
  auto_create_subnetworks = false
}

resource "google_compute_subnetwork" "security_subnet" {
  name                     = "security-subnet"
  ip_cidr_range            = "10.10.0.0/24"
  private_ip_google_access = true

  log_config {
    aggregation_interval = "INTERVAL_5_SEC"
    flow_sampling        = 0.2
    metadata             = "INCLUDE_ALL_METADATA"
  }
  region  = "us-central1"
  network = google_compute_network.security_vpc.id
}
