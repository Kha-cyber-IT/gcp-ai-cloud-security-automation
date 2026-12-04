resource "google_storage_bucket" "security_reports" {
  name     = "kkgcplabs01-047-security-reports"
  location = "US-CENTRAL1"

  storage_class               = "STANDARD"
  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  force_destroy              = false

  versioning {
    enabled = true
  }

  labels = {
    environment = "lab"
    purpose     = "security-reports"
  }
}
