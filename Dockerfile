# TODO: Choose a Python 3.12 base image.

WORKDIR /app
COPY requirements.txt .
# TODO: Install the Python dependencies.

COPY . .
EXPOSE 5000
# TODO: Set the command that starts the application.
