variable "allowed_ips" {
  type        = list(any)
  description = "List of ip addresses allowed to access resources."
  default     = null
}

variable "bucket_name" {
  type        = string
  description = "Name of resume bucket"
  default     = null
}

variable "table_name" {
  type = string
  description = "Name of the dynamodb table"
  default = null 
}