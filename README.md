# uc9


## powershell

  docker run -d --name mysql-uc9 -e MYSQL_ROOT_PASSWORD=root -e MYSQL_DATABASE=uc9 -p 3306:3306 mysql:8.0

  * verificar conexão com docker
  
  docker ps

  docker logs mysql-uc9 e tem que aparecer ready for connections 

  docker exec -it mysql-uc9 mysql -u root -p
  senha igual a do banco.ini

  show databases; quando aparecer no terminal que está utilizando o mysql

é para aparecer assim: 

  ![alt text](image.png)