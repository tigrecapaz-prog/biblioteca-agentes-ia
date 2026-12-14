<!-- Convertido desde: docker-cheat-sheet.pdf (15 páginas) -->

Page 1 of 15 

## **Docker Cheat Sheet** 

Last modified: 2024-04-13 

© Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Architecture 



<!-- Start of picture text -->
Dockerfile<br>Docker Container<br>Daemon Images<br>Registry<br>docker build<br>docker run Container<br>Docker<br>Client<br>docker pull<br>docker push<br>Container Container Container<br>Storage Drivers<br>R/W layer R/W layer R/W layer<br>Driver   FS  Level<br>Image layer<br>overlay2 ext4, XFS (ftype=1) File<br>Image layer<br>Copy-on- Image fuse-overlayfs Any  File<br>Write (R/O)<br>Image layer<br>btrfs BTRFS   Block<br>Base image layer<br>zfs ZFS on Linux (ZoL)  Block<br>vfs Any (no CoW) File<br><!-- End of picture text -->

|Images||
|---|---|
|`docker images <repo>:<tag>`|List all images in`<repo>`filtered by`<tag>`(both are optional)|
|…`-a`|Show all images (i.e. include intermediate images)|
|…`-f “dangling=true”`|Leaf images with no tags attached (e.g. if removed by later build)|
|…`-f “label=<value>”`|Show images with attached label|
|…`--no-trunc`|Don’t truncate image IDs|
|…`--digests`|Show digests|
|`docker inspect <image>`|Display detailed information about`<image>`|
|`docker rmi <image>`|Deletes local image`<image>`|
|`docker image prune`|Deletes all dangling local images (i.e. those not used by a named image)|
|…`-a`|Also delete unused local images (i.e. those not referenced by a container)|
|`docker history <image>`|Show the layers used to build a specified image|



_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** Page 2 of 15 

Last modified: 2024-04-13 © Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Building 

|`docker build -t <image> <dir>`|Builds`<image>` using bui|ld contex|t`<dir>`co|ntaining`Do`|`ckerfile`|
|---|---|---|---|---|---|
|`docker build -t <image>:<tag> .`|Builds image`<image>`wi|th tag`<t`|`ag>`using|current dir as|build context|
|…`--builder <name>`|Use alternative building in|stance`<n`|`ame>`|||
|…`--build-arg <var>=<value>`|Specify value for paramete|r declared|with`ARG`|in`Dockerf`|`ile`|
|…`-f <path>`|Look for`Dockerfile`at|`<path>`i|nstead of`<`|`dir>/Dock`|`erfile`|
|…`--no-cache`|Bypass the build cache|||||
|…`--cache-from=<src>`|Use`<src>`as source for c|ached ima|ges|||
|…`--cache-to=<dst>`|After build, exports interm|ediate im|ages to ca|che`<dst>`||
|…`--rm`|Remove any intermediate|container|s after succ|essful build||
|…`--secret id=<id>,src=<file>`|Exposes`<file>`as secret|`<id>`to|match a`ty`|`pe=secret`|mount|
|`docker buildx create <opts> <name>`|Creates a new builder inst|ance||||
|…`--name <name> --append`|Instead of creating a new b|uilder, ap|pend new|node to build|er`<name>`|
|…`--driver <name>`|Use build driver`<name>`|||||
|…`--driver-opt “<opt>=<val>,…”`|Pass driver-specific option|i s as comm|i   a-separat|i   ed`<opt>=<`|`val>`list|
|…`--use`|Also switch to newly-creat|ed buildin|g, as with|`docker bu`|`ildx use`|
|`docker buildx use <name>`|Use specified builder from|i   now on||||
|…`--default`|Set building as default for|current co|ntext|||
|…`--global`|Builder persists even after|context is|changed|||
|`docker buildx ls`|Lists existing builder insta|nces, with|current on|e marked wi|th`*`|
|`docker buildx rm <name>`|Removes the specified (or|i  current if|i    omitted) b|i     uilder instan|i      ce|
|Driver<br>Notes|Auto load<br>image|Cache<br>export|Tarball<br>output|Multi-arch<br>images|BuiltKit<br>configuration|
|`docker`<br>Uses bundled BuildKit (d|efault)<br>✅|||||
|`docker-container`<br>Creates BuildKit in conta|iner|✅|✅|✅|✅|
|`kubernetes`<br>Creates BuildKit in Kuber|netes cluster|✅|✅|✅|✅|
|`remote`<br>Connects to remote Built|Kit daemon|✅|✅|✅|External|
|Driver Options:`docker-contai`|`ner`|||||
|`image`<br>Sets BuildKit image to use in con|tainer<br>`cpuset-cp`|`us` Limits|the set of|CPU cores us|ed by container|
|`memory`<br>Set maximum memory usage of|container<br>`cpuset-me`|`ms` Limits|set of CPU|memory no|des available|
|`memory-swap` Sets swap memory limit for cont|ainer<br>`network`|Set ne|twork mod|e for the con|tainer|
|`cpu-quota`<br>Imposes CPU CFS quota on conta|iner<br>c`group-par`|`ent`|Only wh|en using`cgr`|`oupfs`driver|
|`cpu-period`<br>Sets CPU CFS scheduler period o|n container<br>`restart-p`|`olicy`|See`res`|`tart`in com|pose reference|
|`cpu-shares`<br>Configures CPU share (relative) o|i    f container<br>`env.<var>`||Sets val|ue of environ|ment`<var>`|



_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

Page 3 of 15 

## **Docker Cheat Sheet** 

Last modified: 2024-04-13 

© Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Shell Form vs. Exec Form 



<!-- Start of picture text -->
Defaults Dockerfile Command-line<br>docker build RUN <cmd><br>/bin/sh -c <cmd><br>/bin/sh -c SHELL <cmd><br>Linux default /bin/sh -c <e> <cmd><br>ENTRYPOINT <e> --entrypoint <e><br>docker run CMD <cmd> <cmd><br>docker build RUN <cmd> <cmd><br>ENTRYPOINT <e> --entrypoint <e> <e> <cmd><br>docker run CMD <cmd> <cmd><br>Shell Form<br>RUN <cmd> <arg><br>Exec Form<br>RUN ["<cmd>", "<arg>"]<br><!-- End of picture text -->

# Containers 

|`docker run <image>`|Starts container with`<image>`and runs`CMD`from`Dockerfile`|
|---|---|
|`docker run <image> <cmd>`|Starts container with`<image>`and runs`<cmd>`|
|…`-a <stream>`|Attach only to`<stream>`(default is`stdout`and`stderr`)|
|… …`-d`_or_`--detach`|Detached mode: run container in background, print container ID|
|…`-e <var>=<value>`|Set environment variable`<var>`to`<value>`(or current value if omitted)|
|…`--entrypoint <cmd>`|Override the`ENTRYPOINT`from`Dockerfile`|
|…`-h <hostname>`|Set the hostname in the container to`<hostname>`|
|…`-i -t`|Interactive mode (keep`stdin`open) and allocate pseudo-TTY|
|…`--ip <addr4> --ip6 <addr6>`|Sets IPv4 address to `<addr4>`and IPv6 address to`<addr6>`|
|…`-m <size>`|Set memory limit to`<size>`(e.g.`512MB`or`2GB`)|
|…`--mount type=bind,src=<s>,dst=<d>`|Bind mount`<s>`on host into`<d>`within container|
|…`--mount type=volume,src=<n>,dst=<d`|`>`Bind volume named`<n>`on host into`<d>`within container|
|…`--name <name>`|Set container name to`<name>`|
|…`--network=<net>`|Connect container to`<net>`, created with`docker network create`|
|…`-p <ip>:<hport>:<cport>/tcp`|Bind container TCP port`<cport>`to`<hport>`of host interface`<ip>`|
|…`--read-only`|Mount container’s root filesystem as read-only|
|…`-w <dir>`|Set current working directory in the container to`<dir>`|



_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

Page 4 of 15 

## **Docker Cheat Sheet** 

Last modified: 2024-04-13 

© Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Containers (cont.) 

|`docker attach <container>`|Attach terminal to standard in/out/error of command in`<container>`|
|---|---|
|`docker cp <container>:<src> <dst>`|Copy file`<src>`in`<container>`to`<dst>`on host|
|`docker commit <container> <image>`|Write`<container>`current filesystem to`<image>`|
|`docker create <image>`|As`docker run`, but doesn’t start the container|
|`docker diff <container>`|Show changes to filesystem in`<container>`since it was created|
|`docker exec <container> <cmd>`|Run additional command`<cmd>`in`<container>`|
|`docker inspect <container>`|Show detailed information about`<container>`in JSON|
|`docker kill -s SIGHUP <container>`|Send signal`SIGHUP`to command in`<container>`(default`SIGKILL`)|
|`docker logs --follow <container>`|Show logged`stdout`in`stderr`data, and continue to follow them|
|…`--since <datetime>`|Show all logs captured after`<datetime>`(either ISO, or`15m`,`30s`, etc.)|
|…`--tail <lines>`|Show only the most recent`<lines>`lines|
|`docker ps -a`|Show all containers (or just running ones without`-a`)|
|`docker ps --last <n>`|Show only`<n>`most recently created containers  (also implicitly sets`-a`)|
|`docker pause <container>`|Pause execution of all processes in`<container>`as if with`SIGSTOP`.|
|`docker unpause <container>`|Restarts execution previously stopped with`docker pause`|
|`docker port <container>`|Display port mappings for`<container>`|
|`docker rename <old> <new>`|Rename container`<old>`to`<new>`|
|`docker restart <container>`|Restart`<container>`|
|`docker rm <container>`|Delete`<container>`|
|`docker stop <container>`|Stop`<container>`with`SIGTERM`, then`SIGKILL`after timeout|
|`docker start <container>`|Start stopped`<container>`|
|`docker stats`|Display a live data string for running containers|
|`docker top <container>`|Display the running processes in`<container>`|



# Mounts 



<!-- Start of picture text -->
Container<br>tmpfs Bind<br>mount mount<br>Memory Filesystem<br>Directory<br>tmpfs<br>Docker storage area<br>Volume Volume<br>Volume mount<br><!-- End of picture text -->

- Volumes use a volume driver to store volumes 

- Default volume driver is `local` 

- Takes no options on Windows 

- On Linux, takes options similar to `mount` command 

- `docker volume create --driver local \` 

- `--opt type=nfs \` 

- `--opt o=addr=1.2.3.4,rw \` 

- `--opt device=:/remote/path` 

- Further volume drivers are added by volume plugins 

- Run `docker info` and look for `Plugins:` / `Volume:` 

_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** Page 5 of 15 

Last modified: 2024-04-13 

© Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Volumes 

|`docker volume create <vol>`|Create volume`<vol>`(if omitted, Docker generates a random name)|
|---|---|
|…`-d <driver>`|Use alternative driver`<driver>`(typically requires volume plugins)|
|…`-o <option>=<value>`|Pass options directly to the volume driver (seeMountssection above)|
|`docker volume inspect <vol>`|Displays information about`<vol>`as JSON|
|`docker volume ls`|List all currently known volumes|
|`docker volume prune -a`|Remove volumes not used by any containers (without`-a`, only unnamed)|
|`docker volume rm <vol>`|Delete volume`<vol>`, will fail if used by at least one container|



# Registries 



<!-- Start of picture text -->
Registry<br>Local Cache<br>Namespace<br>Repo Image Tag<br>Repository<br>Image Tag docker pull Repo Image Tag<br>Image Tag<br>Image Tag<br>Registry server Namespace Repository Tag<br>Repository docker pull registry.access.redhat.com  /  ubi8  /  ubi  :  8.1<br>Image Tag<br>docker pull nginx (Default)  docker.io nginx (Default)  latest<br>Image Tag<br>docker pull <name>:<tag> Download image from repository  <name>  at tag  <tag><br>…  -a Pull all tags within the repository<br>docker login <host> Log in to a specified registry<br>docker tag <i> <host>/<repo>:<tag> Tag image  <i>  for pushing to  <repo>  on  <host>  with tag  <tag><br>docker push <host>/<repo>:<tag> Upload image  <repo>:<tag>  to same repository on registry  <host><br>docker search <host>/<term>  Search for  <term>  on registry  <host>  (Docker Hub if not specified)<br><!-- End of picture text -->

# Cache Source/Destination Specifications 

|`type=local,src=<path>,tag=<tag>`|Push / pull from local  directory (`s/src/dest/`on export)|
|---|---|
|`type=registry,ref=<host>/<repo>:<tag>`|Push / pull from remote registry|
|`type=inline`|Embed the cache in the image, and push them both together|
|`mode=max`<br>Include intermediate layers (export only)|`ignore-error=true`Ignore errors (export only)|



_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** Page 6 of 15 

Last modified: 2024-04-13 

© Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Dockerfile 



<!-- Start of picture text -->
Dockerfile Layers Multi-stage Build<br>FROM golang:1.22.1 as builder<br>FROM ubuntu:latest ubuntu : latest WORKDIR /src/myapp File copied fromearlier stage<br>COPY app.go .<br>Layers are<br>RUN mkdir -p /home/hello /home/hello created in RUN go build -o myapp Most<br>the order FROM alpine:latest recent<br>COPY hello.txt /home/hello /home/hello/hello.txt specified WORKDIR /root/ FROM<br>directive<br>COPY --from=builder /src/myapp/myapp . used as<br>RUN chmod 600 /home/hello/hello.txt -rw------- hello.txt CMD ["./myapp"] final<br>image<br><!-- End of picture text -->

|`FROM <image>:<tag> AS <name>`|Start new stage named`<name>` with `<image>:<tag>`as base image|
|---|---|
|…`--platform=<platform>`|Select`<platform>`from a multi-platform image|
|`RUN [“<cmd>”, “<arg>”, … ]`|Execute`<cmd> <arg> …`when building image (execform)|
|`RUN <cmd> <arg>`|Execute`<cmd> <arg> …`when building image (shellform)|
|`RUN <<EOF`|Execute multiple commands in one step (shellform, heredoc)|
|`#!/usr/bin/env python`|_Optionally_, a shebang line can define an alternative shell|
|`<cmd>`|Each command is run with the specified shell|
|`<cmd>`|The entire block is considered one “command” and creates one layer|
|`EOF`|Terminate with a line containing_only_delimiter specified on the first line|



```
RUN --mount=type=bind,from=<stage>,source=<src>,target=<dst> <cmd>
```

Bind mounts `<src>` in earlier stage `<stage>` (or build context if omitted) at `<dst>` in container for running `<cmd>` _Tip: Bind mounted files only persist for a single instruction and so the file doesn’t exist in the final image, which can be more efficient._ 

```
RUN --mount=type=cache,target=<dst>,sharing=locked <cmd>
```

Mount empty directory for caching at `<dst>` in container for running `<cmd>` using single-writer locking (default is `shared` ) 

`RUN --mount=type=tmpfs,target=<dst>,size=<size> <cmd>` Mount a `tmpfs` at `<dst>` limited to `<size>` in container for running `<cmd>` 

```
RUN --mount=type=secret,id=<id>,target=<dst> <cmd>
```

Mount secret `<id>` as `<dst>` in container, without including secret in the image (see `--secret` option to `docker build` ) 

|`RUN --mount=type=ssh <cmd>`|Allow container to access keys from host SSH agent for running`<cmd>`|
|---|---|
|…`--network=<type>`|Specify`<type>`as`none`for no network,`host`for host’s network|
|`CMD [“<cmd>”, “<arg>”, … ]`|Set default run command to`<cmd>`(execform)|
|`CMD <cmd> <arg>`|Set default run command to`<cmd>`(shellform)|
|`ENTRYPOINT <cmd>`|Set prefix for run commands (execandshellforms, see diagram p.2)|
|`SHELL [“<cmd>”, … ]`|Override platform’s default shell (execform only, see diagram p.2)|
|`COPY <src> … <dst>`|Copies file(s)`<src>`(relative to context) into`<dst>`(relative to PWD)|
|…`--from=<src>`|Instead of build context, copy from specified stage or other image|
|…`--chown=<u>:<g> --chmod=<p>`|Specify owner user`<u>`, group`<g>`and permissions`<p>`of target|
|…`--link`|Places copied files into their own snapshot layer for better build caching|
|`WORKDIR <dir>`|Sets PWD, if not absolute then relative to existing PWD|



_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

Page 7 of 15 

## **Docker Cheat Sheet** 

Last modified: 2024-04-13 

© Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Dockerfile (cont.) 



<!-- Start of picture text -->
Dockerfile With  COPY With  COPY --link Dockerfile<br>Snapshot #1 parent = null Snapshot #1 parent = null<br>FROM alpine:latest FROM alpine:latest<br>bin/ dev/ etc/ root/ bin/ dev/ etc/ root/<br>usr/ var/ usr/ var/<br>Snapshot #2 parent = #1 Snapshot #2 parent = null<br>COPY one / COPY --link one /<br>bin/ dev/ etc/ root/ one<br>usr/ var/ one<br>Snapshot #3 parent = #2 Snapshot #3 parent = null<br>COPY two / COPY --link two /<br>bin/ dev/ etc/ root/ two<br>usr/ var/ one two<br>Final Image Final Image<br>Blob snapshot #1 Blob snapshot #1<br>When files are changed, caches Diff snapshot #1 snapshot #2 Blob snapshot #2 Since these layers are not diffed,<br>they are independent of other layers<br>cannot be used as the layers are and cached versions can be used<br>already merged Diff snapshot #2 snapshot #3 Blob snapshot #3<br>more effectively<br>ADD <src> … <dir> Similar to  COPY  but supports fetching from remote URLs as well<br>ADD http://eg.com/x.txt dst/   Due to trailing slash, creates files  dst/x.txt<br>ADD foo.tar <dir>   Will be unpacked in  <dir>  (also if compressed with gzip, bzip2 and xz)<br>…  --link --chown --chmod Same meaning as for  COPY<br>…  --checksum=<algo>:<hash>  Validate hash of fetched file with  <algo>  (e.g.  sha256 ) matches  <hash><br>ARG <var>=<default>  Declare build arg  <var>  with default, reference later with  $<var><br>docker build --build-arg <var>=<value>  … to override the value later, at build time<br>ENV <var>=<value>   Sets environment variable  <var>  to  <value>  both at build-  and  runtime<br>Tip: If only required at build time, consider using  ARG , or just setting for just one command, such as:  RUN VAR=value cmd<br>EXPOSE <port>/<proto>  Documents  <port>  as a listen port,  <proto>  is  tcp  if omitted<br>Tip: This doesn’t actually publish ports to the host, but passing  -P  to  docker run  will publish all exposed ports to random host ports.<br>HEALTHCHECK CMD <cmd>  Specifies health check command, or  NONE  instead of  CMD  to disable<br>…  --interval=<duration> Run this time after start, and again at each interval (default  30s )<br>…  --timeout=<duration> A check taking longer than this is considered failed (default  30s )<br>…  --retries=<n> Consider container  unhealthy  after  <n>  consecutive failures (default  3 )<br>LABEL <key>=<value> …  Adds metadata to image, use double quotes as needed<br>MAINTAINER <name>   Sets the Author field, but in general  LABEL  should be used instead<br>ONBUILD <instruction>  Adds a trigger to be executed as if just after FROM in a derived build<br>STOPSIGNAL <signal>  Override default  SIGTERM  sent by  docker stop<br>USER <user>:<group>  Sets default user and (optionally) group for remainder of stage<br>VOLUME [“<dir>”]   Creates specified mount point linked to new anonymous volume on host<br><!-- End of picture text -->

_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** Page 8 of 15 

Last modified: 2024-04-13 

© Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Docker Compose 

|Config<br>Config<br>Config<br>`docker compose up`|
|---|
|`compose.yaml`|
|`Dockerfile`<br>`Dockerfile`<br>`Dockerfile`|
|`docker compose ps`|
|Container<br>Container<br>Container<br>_Stack_<br>`docker compose restart`|
|`docker compose down`|
|`docker compose up`<br>Build, (re)create, start containers, and attach to the merged output of them|
|…`--abort-on-container-exit`<br>Stops all containers once any container exits (cannot be used with`-d`)|
|…`-d`_or_`--detach`<br>Detached mode: run containers in the background|
|…`--force-recreate`<br>Re-create containers even if the image and configuration are the same|
|…`--no-recreate`<br>Don’t re-create containers which already exist|
|…`--wait`<br>Used with detached mode, wait for containers to be running and healthy|
|…`-w`_or_`--watch`<br>Watch sources and rebuild/refresh containers on changes|
|`docker compose down`<br>Stops containers and removes containers, networks, volumes and images|
|…`--remove-orphans`<br>Remove containers for services no longer defined in Compose file|
|…`--rmi`<br>Remove images used by services|
|…`-v`_or_`--volumes`<br>Remove volumes names in Compose file & attached anonymous volumes|
|`docker compose build`<br>Runs only the build step|
|`docker compose config`<br>Display final configuration that will be applied|
|…`--format=json`<br>Renders in JSON instead of YAML|
|…`-o <file>`<br>Outputs to`<file>`instead of`stdout`|
|…`--images`<br>Just display list of images, each on one line|
|…`--services`<br>Just display list of service names, each on one line|
|…`--volumes`<br>Just display list of volume names, each on one line|
|`docker compose cp <svc>:<src> <dst>`Copy files from`<src>`in container for`<svc>`to local`<dst>`|
|`docker compose create`<br>Runs only the container creation step|
|`docker compose events`<br>Stream events for all containers in the stack|
|…`--json`<br>Render events in JSON format|
|`docker compose exec <svc> <cmd>`<br>Equivalent to`docker exec`in container of specified`<svc>`|
|`docker compose images`<br>Lists images used by the containers in the stack|
|`docker compose kill`<br>Force stop containers|



_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** Page 9 of 15 

Last modified: 2024-04-13 © Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Docker Compose (cont.) 

|`docker compose logs`|Displays log output from all services|
|---|---|
|`docker compose ls`|Lists running Compose projects|
|`docker compose pause`|Pauses all containers in the project|
|`docker compose unpause`|Unpauses containers paused with`docker compose pause`|
|`docker compose port <svc> <port>`|Prints the public port bound to private`<port>`in`<svc>`|
|`docker compose ps`|Lists all containers for the project, including status and exposed ports|
|`docker compose pull`|Pulls images associated with services, but doesn’t start containers|
|`docker compose push`|Pushes locally built images to their respective registries|
|`docker compose restart`|Restarts all stopped and running services in the project|
|`docker compose rm`|Removes stopped containers from the project|
|…`-s`_or_`--stop`|Also stops containers, if required, before removing|
|…`-v`_or_`--volumes`|Remove any anonymous volumes attached to the containers|
|`docker compose run <svc> <cmd>`|Starts specified`<svc>`from the project and runs`<cmd>`in it|
|…`-d`_or_`--detach`|Detached mode: run containers in the background|
|…`--rm`|Remove container when it exits|
|…`-P`_or_`--service-ports`|Also map all service’s ports from the compose file to the host|
|…`-w <dir>`|Set current working directory in the container to`<dir>`|
|`docker compose start`|Starts existing containers for services in the project|
|`docker compose stop`|Stops running containers in the project without removing them|
|`docker compose top`|Displays running processes in all running containers in projects|
|`docker compose wait <svc>`|Blocks until the first of the specified services stops|
|`docker compose watch`|Watches build contexts for services and rebuild/restart when they change|



# Docker Compose File 



<!-- Start of picture text -->
Key: Leaf node Parent node Subtree shown elsewhere<br>compose.yaml name:  Name<br>services: Service name Service specification<br>networks: Network name Network specification<br>volumes: Volume name Volume specification<br>configs:<br>Not yet documented in this cheat sheet<br>secrets:<br><!-- End of picture text -->

_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** 

Page 10 of 15 

Last modified: 2024-04-13 © Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Docker Compose File (Service Specification) 



<!-- Start of picture text -->
Service specification<br>annotations: org.opencontainers.image.authors: andy Add one or more annotations to the container<br>attach: false Don't collect service logs, until requested<br>build: path Path of a build context directory containing a  Dockerfile<br>build: Build specification If options must be specified, see  build specification  later<br>command:  command Override command specified in image<br>configs: Not yet documented in this cheat sheet<br>container_name:  name Specify custom container name<br>depends_on: service-name Short syntax: just list the names of services which must be started before this one<br>service-name Long syntax: more details specified by child items<br>restart: true Restart container when dependency updates<br>condition: service_started Dependency met when started<br>service_healthy Dependency met when healthy<br>Met when exits<br>service_completed_successfully<br>successfully<br>required: false If dependency isn't available, warn but still start container<br>deploy: Deploy specification<br>develop: watch:<br>path:  directory Path to watch for changes<br>ignore: pattern Ignore changes in specified files<br>action: rebuild Rebuild image when target changes<br>sync Resync files to running container<br>sync+restart As  sync  but also restart container<br>target:  directory Used with  sync  action, destination for copy<br>devices: host-path : container-path Device mappings for created containers<br>dns: DNS server Specify DNS server(s) for created containers<br>domainname:  name Specify custom domain name for the container<br>hostname:  name Specify custom hostname name for the container<br>entrypoint:  cmd Override  ENTRYPOINT  in  Dockerfile<br>env_file:  file Read environment variables from specified file<br>environment: variable : value Set one or more environment variables directly<br>expose: port specification Specifies incoming port(s) to expose to other containers in the project<br>extends: Pull configuration from a service in another compose.yaml file—full documenation out of scope of this cheat sheet<br>external_links: service : alias Link to containers outside this project<br>extra_hosts: hostname  = ip Add entries to  /etc/hosts  in container<br><!-- End of picture text -->

_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** Page 11 of 15 

Last modified: 2024-04-13 

© Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Docker Compose File (Service Specification, cont.) 



<!-- Start of picture text -->
Service specification<br>healthcheck: test:  cmd<br>interval:  interval For details of the purpose of these<br>parameters, take a look at the<br>HEALTHCHECK  entry in the<br>timeout:  interval Dockerfile  section<br>retries:  N<br>hostname:  name Declare a custom hostname to use for the container<br>image:  registry  /  project  /  image  :  tag Instead of building, pull specified image<br>init: true Runs an init process (PID 1) that forwards signals and reaps processes<br>labels: name  :  value Specify labels to attach to container<br>links: service  :  alias Defines network links to containers in another service<br>logging: driver:  name Logging driver (available values are platform-specific)<br>options: name  :  value Options are driver-specific<br>network_mode: none Disable container networking<br>host Raw access to host's network interface<br>Mutually exclusive<br>service:  service Access to specified service only<br>networks: network Attach container to network(s) defined under top level  networks:<br>aliases: alias Alternative hostname(s) on network<br>ipv4_address:  addr<br>Static IP addresses on the network<br>ipv6_address:  addr<br>link_local_ips: addr Declare IPs as link-local<br>mac_address:  addr MAC address of container's interface<br>priority:  N Order in which container is connected to networks, highest first<br>platform:  os  /  arch  /  variant Target platform for the containers<br>Short syntax: optional host IP addr, then port or range,<br>ports: host-addr  :  ports / proto<br>then optional  /tcp  or  /udp<br>- name:  name Human-readable name for the port<br>target:  port<br>published:  start  -  end Publish to an available host port in this range<br>host_ip:  addr Host address to bind to (all addresses if not specified)<br>protocol: udp UDP port (default is TCP)<br>Optional application protocol, may allow richer<br>app_protocol:  protocol<br>behaviour from compose for protocols it supports<br>mode: host Publish host port on each node<br>ingress Load-balance port<br><!-- End of picture text -->

_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** Page 12 of 15 

Last modified: 2024-04-13 © Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Docker Compose File (Service Specification, cont.) 



<!-- Start of picture text -->
Service specification<br>privileged: true Run service container with elevated privileges<br>profiles: profile Services attached to profiles are only started once one of the profiles is activated<br>pull_policy: always Always pull image from registry<br>never Only use cached image, or fail with error<br>missing Pull from registry if not cached locally<br>build Always rebuild the image, even if present<br>read-only: true Create container with a read-only filesystem<br>restart: no Never restart this container on termination<br>always Always restart this container on termination, until container is removed<br>on_failure:  N Restart on error exit status ( N  is optional max retries)<br>unless-stopped Restart regardless of exit status, until stopped or removed<br>secrets: Not yet documented in this cheat sheet<br>stop_grace_period:  duration Delay before sending  SIGKILL  if  SIGTERM  doesn't work when stopping<br>stop_signal:  signal Signal to use instead of  SIGTERM  to stop the service<br>sysctls: name  =  value Kernel parameters to set in the container<br>tmpfs:  dir Mount  tmpfs  at specified mount(s) point in container<br>tty: true Allocate a TTY for the container<br>ulimits: name  =  value Specify ulimits as either single values, or soft/hard limits<br>name soft value<br>hard value<br>user:  user Override the user owning the process—if not set, use  Dockerfile USER , if set, or  root<br>volumes: volume  :  container_path  :  mode Short syntax for volume mount (mode is  ro  or  rw )<br>- type: volume tmpfs npipe<br>bind cluster<br>source:  src Host path for bind, or volume name<br>target:  dst Mount point within the container<br>read_only: true<br>bind:<br>volume: Configure additional type-specific options<br>tmpfs:<br>volumes_from: service   :  mode Mount all volumes from specified service,mode defaults to  rw  if omitted<br>container:  name   :  mode As above, but for containers not managed<br>by Compose<br>working_dir:  dir Override the container's working directory ( WORKDIR  from  Dockerfile )<br><!-- End of picture text -->

_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** Page 13 of 15 

Last modified: 2024-04-13 © Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Docker Compose File (Service Specification, cont.) 



<!-- Start of picture text -->
Build specification<br>context:  path or url Build context path or Git URL—defaults to same directory as Compose file<br>dockerfile:  filename Alternative  Dockerfile  name<br>dockerfile_inline:  string Specify  Dockerfile  within the Compose file using YAML multi-line string<br>args: var :  value Supply build arguments, as  docker build --build-arg<br>ssh: ID  =  path Define SSH authentications for builder to use<br>cache_from: type=local,src= path Local source for image cache<br>image  :  tag Shortcut for  type=registry,ref= image : tag<br>cache_to: dst List of locations to push intermediate images (same format as  cache_from )<br>additional_contexts: name :  path or url Additional contexts (builder specific)<br>extra_hosts: hostname  =  IP As at service level, but at build time<br>privileged: true Run build container with elevated privileges<br>labels: name : value Specify labels to attach to image<br>no_cache: true Disable image builder cache, but only layers declared in the  Dockerfile<br>pull: true Always pull referenced images, even if available in local image store<br>networks: See specification under service Set the networks to connect to during build<br>target:  stage The stage to build, as defined in a multi-stage  Dockerfile<br>secrets: Not yet documented in this cheat sheet<br>tags: image  :  tag Additional tag mappings to associate with build images<br>ulimits: See specification under service Set ulimits at build time<br>platforms: platform Target platforms to build (error if the service's platform is not included)<br>Deploy specification<br>endpoint_mode: vip Assign service a virtual IP as a front-end, hides client IPs from service<br>dnsrr<br>labels: name : value Specify labels to attach to service (not container)<br>mode: global One container per physical node<br>replicated Multiple containers per physical node<br>placement: Specifies policies for the platform to select physical nodes to run services<br>constraints: name : value Requirements of the node that must be satisfied<br>preferences: name : value Preferences that should be satisfied if possible<br>replicas:  N If  mode: replicated , specifies number of replica containers<br><!-- End of picture text -->

_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** 

Page 14 of 15 

Last modified: 2024-04-13 © Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Docker Compose File (Service Specification, cont.) 



<!-- Start of picture text -->
Deploy specification<br>resources: Physical resource constraints for the container to run on<br>limits: Prevent container allocating more than this<br>reservations: Minimum amount the platform must guarantee to the container<br>cpus:  N Number of CPU cores, may be decimal (e.g.  '0.50' )<br>memory:  N Amount of memory as a byte value (e.g.  200M )<br>pids:  N Number of PIDs, must be integer<br>devices: Reservations of the devices a container can use<br>- capabilities: [ cap ,  ... ] List of required platform capabilities<br>gpu Generic capability: graphics accelerator<br>tpu Generic capability: AI accelerator<br>driver:  name Specify alternative driver for this devices<br>count: all  or N If  N , reserve at least that many, else all<br>Mututally exclusive<br>device_ids: [ ID ,  ... ] Reserve specified device IDs<br>options: name :  value Driver-specific options<br>restart_policy: If and how containers restart on exit—if specified, overrides service's  restart  field<br>condition: none Never restart containers automatically<br>on-failure Restart containers on any non-zero exit status<br>any Always restart containers regardless of exit status<br>delay:  duration How long to wait between restart attempts (default is zero)<br>max_attempts:  N Max. times to restart container (but failed restarts don't count)<br>window:  duration Services that exit before this window count as failed restarts<br>rollback_config: Specifies how service should be rolled back in case of failed updates<br>update_config: Specifies how the update of services should be handled<br>parallelism:  N Number of containers to update / rollback at a time ( 0  means all at once)<br>delay:  duration Delay between consecutive groups of containers updating / rolling back<br>failure_action: continue Continue even if rollback / update fails (default is  pause )<br>monitor:  duration Duration after update / rollback to monitor for failure<br>max_failure_ratio:  N Failure rate to tolerate during update / rollback<br>order: start-first Start new task before stopping old one (default is  stop-first )<br><!-- End of picture text -->

_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

**Docker Cheat Sheet** 

Page 15 of 15 

Last modified: 2024-04-13 

© Copyright 2024 Andy Peace — <u>https://www.andy-pearce.com</u> Distributed under MIT license — <u>https://opensource.org/license/mit/</u> 



# Docker Compose File (Network and Volume specifications) 



<!-- Start of picture text -->
Network specification<br>driver: bridge Link layer device that forwards frames between containers (default)<br>host Use the host's network interfaces directly (no NAT or port forwarding)<br>overlay In swarm mode, create an overlay network connecting host-specific networks<br>ipvlan VLAN: containers share a MAC address<br>macvlan VLAN: containers have their own MAC address (req. promiscuous mode on host)<br>none Isolate containers from the host and all other containers<br>driver_opts: name :  value Set driver-specific options<br>attachable: true Standalone containers may attach, in addition to services in this Compose project<br>enable_ipv6: true Enables support for IPv6 addresses<br>external: true This network is maintained external to this Compose project, don't create it, expect it to exist<br>ipam: Customise IP address management (IPAM) configuration<br>driver:  name Use a custom IPAM driver (default is  default , if you can believe it)<br>config: Zero or more configuration elements, each a mapping with the following keys<br>- subnet:  subnet-cidr Subnet of network element<br>ip_range:  subnet-cidr Range from which to allocate IPs<br>gateway:  ip-addr Default gateway for subnet<br>aux_addresses: host :  ip-addr Static addresses already in use<br>options: name :  value Set driver-specific options<br>internal: true Isolate this network from external connections<br>labels: name :  value Specify labels to attach to network<br>name:  name Set a custom name, if using special characters or referencing an external network using a build parameter<br>Volume specification<br>driver:  name Specify volume driver for this volume<br>driver_opts: name :  value Set driver-specific options<br>external: true This volume is maintained external to this Compose project, don't create it, expect it to exist<br>labels: name :  value Specify labels to attach to volume<br>name:  name Set a custom name, if using special characters or referencing an external volume using a build parameter<br><!-- End of picture text -->

_Only some options are shown, this is not a comprehensive reference._ Latest version: <u>https://www.andy-pearce.com/docker-cheat-sheet.pdf</u> Docker and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the USA and other countries. 

