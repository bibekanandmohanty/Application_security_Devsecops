variable "region" {
  type    = string
  default = "ap-south-1"
}
variable "project" {
  type    = string
  default = "devsecops-learning"
}
variable "enable_aws" {
  type        = bool
  default     = false
  description = "Opt-in. Nothing is created unless true."
}
variable "tags" {
  type    = map(string)
  default = { Project = "devsecops-learning", Owner = "change-me", Environment = "lab" }
}
