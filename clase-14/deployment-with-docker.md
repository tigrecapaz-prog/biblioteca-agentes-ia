<!-- Convertido desde: Deployment with Docker.pdf (9 páginas) -->





# Deployment with 



**Technical University of Cluj-Napoca** 

## Why Docker? 

- Modern applications -> **microservices** 

   - Made of multiple small services 



- Each microservice runs in its own environment 

   - Dependencies can conflict 

- Docker solves this by packaging apps and their dependencies into **images** , which run as **containers** 



<!-- Start of picture text -->
Technical University of Cluj-Napoca<br><!-- End of picture text -->



### docker 



<!-- Start of picture text -->
docker<br><!-- End of picture text -->

## From Virtual Machines to Containers 

- **Virtual Machine** – emulation of a computer system 

   - Full Operating System + apps -> heavy, slow to start 

   - Role: full OS emulation 

- **Container** – running as a process in <mark>the</mark> user space • Shares Operating System with its host -> light, fast, efficient 

   - Role: process isolation 

- Multiple containers can run on one machine 





**Technical University of Cluj-Napoca** 

## From Virtual Machines to Containers 



|**Features**|**VM**|**Docker**|
|---|---|---|
|Host OS|Any|Linux – based (if installed on Windows<br>it installs a VM with Linux)|
|Guest OS|Any|Linux – based (it uses the kernel of the<br>host operating system)|
|Sandboxing|Full isolation|Can access host through shared<br>filesystem (such as docker-volume)|
|HW Resource requirements|High (like the physical machine<br>emulated)|Low (many containers can run on the<br>same physical machine)|







**Technical University of Cluj-Napoca** 

## How docker works 

**Image = what to run** 

**Container = running instance of an image** 





**Technical University of Cluj-Napoca** 

## Docker image and Dockerfile 

- **Dockerfile –** used to create an image 

• Builds a repeatable environment for your app **Build an image from a Dockerfile #docker build –t <image-name> See all images created #docker image ls** 

**FROM node:18 WORKDIR /app COPY package.json ./ RUN npm install COPY . . CMD npm start EXPOSE 3000** 

### Dockerfile 





**Technical University of Cluj-Napoca** 

## Docker Container Lifecycle 

**Run a container from an image** 

**#docker run –d –p 8080:8080 myapp** 

**List all containers #docker ps** 

**Stop a container #docker container stop myapp** 

**Start an existing container #docker container start myapp** 







**Technical University of Cluj-Napoca** 

## Docker Volumes and Networks 

- **Volume =** shared folder between container and host 

- **Network =** containers can connect together through it 

**Create a volume #docker volume create mydata** 

**Create a network** 

**#docker network create mynet** 





**Technical University of Cluj-Napoca** 

## Docker Containers 

- **docker-compose.yml –** define multiple containers 

- Specify volumes, ports, image, all from one file 

### **Run all services from the docker compose** 

**#docker-compose up -d** 

**services: backend: build: <image-name> ports: "8080:8080" frontend: build: <image-name> ports: "3000:3000"** 

### docker-compose.yml 





**Technical University of Cluj-Napoca** 

