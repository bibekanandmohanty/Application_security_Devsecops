# Terraform
Purpose: optional ECR repo and encrypted private log bucket. Default enable_aws=false creates NOTHING.
Cost: lab-scale ECR/S3 storage is cents/month; each KMS key is about USD 1/month while it exists.
  terraform init && terraform validate && terraform plan -var-file=example.tfvars
  terraform apply -var enable_aws=true      # opt-in
  terraform destroy -var enable_aws=true    # cleanup
STATUS: written but NOT yet validated with the terraform CLI. Run validate + checkov, then record evidence.
No VPC/EC2 are created: DAST runs against a local container, avoiding exposure and cost.
