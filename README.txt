name: Joshua Rowan
eid: jtr3264
comments: none

Steps
-----

Build container:
-----------------

docker build -t 1000-assignment1:latest .

Run container:
---------------

docker run -p 5000:5001 -v "$(pwd)":/hostfolder/ -e GREETING="Spring was earlier." -d --name assignment1 1000-assignment1:latest


Try the application:
----------------------

curl http://localhost:5000/
curl http://localhost:5000/greetings
curl http://localhost:5000/listcontents


See container logs:
--------------------
docker logs assignment1


Go inside the container:
------------------------
docker exec -it assignment1 /bin/bash


Stop container:
---------------
docker stop assignment1


Remove container:
-------------------
docker rm assignment1

