# Start with a small image containing Python 3.12.
FROM python:3.12-slim

# Set the container's working directory.
WORKDIR /app

# Copy the list of Python dependencies into the image.
COPY requirements.txt .

# Install the dependencies in the image.
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application and its templates into the image.
COPY . .

# Document the port used by the app in the container.
EXPOSE 5000

# Start Flask when a container runs.
CMD ["python", "app.py"]
# Listen on all container network interfaces so Docker can reach Flask.
ENV HOST=0.0.0.0
