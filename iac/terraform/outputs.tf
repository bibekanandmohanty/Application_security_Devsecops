output "ecr_repository_url" {
  value = try(module.ecr[0].repository_url, null)
}
output "log_bucket" {
  value = try(module.log_bucket[0].bucket, null)
}
