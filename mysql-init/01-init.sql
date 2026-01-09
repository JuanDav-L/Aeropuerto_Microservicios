-- Dar permisos al usuario root para conectarse desde cualquier host
-- NOTA: La contraseña de root se configura a través de la variable de entorno MYSQL_ROOT_PASSWORD
-- en docker-compose.yml. Este script solo otorga permisos si es necesario.
-- Si necesitas cambiar la contraseña, hazlo desde las variables de entorno, no aquí.
GRANT ALL PRIVILEGES ON *.* TO 'root'@'%' WITH GRANT OPTION;
FLUSH PRIVILEGES; 