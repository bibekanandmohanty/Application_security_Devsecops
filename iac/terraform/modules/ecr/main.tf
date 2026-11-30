variable "name" {
  type = string
}
resource "aws_kms_key" "ecr" {
  description         = "ECR encryption"
  enable_key_rotation = true
}
resource "aws_ecr_repository" "this" {
  name                 = var.name
  image_tag_mutability = "IMMUTABLE"
  image_scanning_configuration {
    scan_on_push = true
  }
  encryption_configuration {
    encryption_type = "KMS"
    kms_key         = aws_kms_key.ecr.arn
  }
}
output "repository_url" {
  value = aws_ecr_repository.this.repository_url
}
