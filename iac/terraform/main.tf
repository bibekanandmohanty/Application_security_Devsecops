data "aws_caller_identity" "current" {
  count = var.enable_aws ? 1 : 0
}
module "ecr" {
  count  = var.enable_aws ? 1 : 0
  source = "./modules/ecr"
  name   = "${var.project}-app"
}
module "log_bucket" {
  count  = var.enable_aws ? 1 : 0
  source = "./modules/log_bucket"
  name   = "${var.project}-logs-${data.aws_caller_identity.current[0].account_id}"
}
