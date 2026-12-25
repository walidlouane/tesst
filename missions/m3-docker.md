# M3 — Package the app (25 min)

A working app on one machine is only the beginning.
The startup needs a portable package.

## Concept
An image contains the app and its environment. A container is a running instance of the image. Port publishing connects a container port to a host port.

## Tasks
1. Stop your local Flask process.
2. Finish the Dockerfile's TODOs for Python 3.12.
3. Build an image tagged `mission` using `docker build`.
4. Run it using `docker run -p 5000:5000 --env-file .env mission`.
5. Open the forwarded port. Diagnose and resolve any connection problem in the container configuration. Rebuild and run again.
6. Commit the Dockerfile to main and push it.

## Success check
Show the page and /health coming from your running container. Stop it before moving on.
