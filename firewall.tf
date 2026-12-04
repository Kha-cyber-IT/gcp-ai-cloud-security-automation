resource "google_compute_firewall" "internal_access" {
  name      = "security-allow-internal"
  network   = google_compute_network.security_vpc.name
  direction = "INGRESS"
  priority  = 1000

  source_ranges = ["10.10.0.0/24"]

  allow {
    protocol = "tcp"
    ports    = ["443"]
  }

  log_config {
    metadata = "INCLUDE_ALL_METADATA"
  }
}
