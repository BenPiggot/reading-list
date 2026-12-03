resource "azurerm_resource_group" "main" {
  name     = "rg-reading-list"
  location = var.location
}

resource "azurerm_mssql_server" "main" {
  name     = "sql-reading-list-benpiggot"
  resource_group_name = azurerm_resource_group.main.name
  location = azurerm_resource_group.main.location
  version = "12.0"
  administrator_login          = "readinglistadmin"
  administrator_login_password = var.db_admin_password
}

resource "azurerm_mssql_firewall_rule" "me" {
  name                = "my-ip"
  server_id           = azurerm_mssql_server.main.id
  start_ip_address    = var.my_ip
  end_ip_address      = var.my_ip
}

output "server_name" {  
  value = azurerm_mssql_server.main.name
}
output "server_fqdn" {
  value = azurerm_mssql_server.main.fully_qualified_domain_name
}