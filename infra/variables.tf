variable "subscription_id" {
  description = "The subscription ID for the database resources"
  type        = string
}
variable "my_ip" {
  description = "The IP address to allow access to the database"
  type        = string
}
variable "db_admin_password" {
    sensitive   = true
    description = "The admin password for the database"
    type        = string
}
variable "location" {
    default     = "westus3"
    description = "The location for the database resources"
    type        = string
}   
