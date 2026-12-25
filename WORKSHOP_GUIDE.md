# Mission: Deploy — Participant guide

*A hands-on DevOps escape room for beginners · 120 minutes · teams of 2–3*

The startup's only DevOps engineer has left. Your team has two hours to rescue its application and deliver a verified release.

You will work in a separate GitHub repository and use Codespaces for all terminal commands. Follow the steps in order, read the expected failures, and show your mentor each success check.

## The route to launch

| Time | Stage | What you will achieve |
| --- | --- | --- |
| 00–15 | Setup | Create your team's repository and development environment |
| 15–30 | M1 · Git | Collaborate using a branch, commit and pull request |
| 30–45 | M2 · Configuration | Start the application with environment variables |
| 45–70 | M3 · Docker | Package the app and fix container networking |
| 70–100 | M4 · CI/CD | Automate tests, recover a broken PR and publish an image |
| 100–110 | Finale | Pull and run the delivered image |
| 110–120 | Debrief or optional bonus | Explain what you built |

**Team roles:** Rotate the keyboard between missions. One teammate operates the terminal, another follows the guide and reviews changes, and a third, if present, checks the results.

After each mission, your mentor validates the work and gives you a code. Keep each code until you can enter it on the dashboard. The finale uses all four words in mission order.

---

## M0. Set up your team

### Create a team repository

1. Open the [Mission: Deploy template](https://github.com/Walid-Ksm/mission-deploy).
2. Select **Use this template → Create a new repository**.
3. Choose your team's owner, name the repository using a unique team name (for example, mission-deploy-orbit), and select the visibility agreed with your mentor.
4. Open **Settings → Collaborators** and invite your teammates.
5. From your newly created repository, click **Code → Codespaces → Create codespace on main**.
6. Wait until the setup finishes, then open the terminal at the bottom of the editor.

Each team has its own main branch. All workshop commits and pull requests go into your team's repository. Use the Explorer in Codespaces to edit files, then save with Ctrl+S.

### Confirm your environment works

Run each of these commands in the Codespaces terminal.

```bash
# Check that the required Python version is installed.
python --version

# Check that Docker is installed.
docker --version

# Confirm that the Docker engine is running and accessible.
docker info

# Run the application tests before making any changes.
python -m pytest
```

You should have Python 3.12, a working Docker engine, and all tests passing (3 tests with the current starter including the mission unlock test).

If the Codespace is in recovery mode, open **View Creation Log** and ask your mentor for help. The current template already includes the Docker-in-Docker compatibility fix.

---

## M1. Git — Register the rescue crew

**Concept:** Git records changes to files. A branch lets you work independently. A pull request lets teammates review changes before merging them into the main branch.

### 1. Create a branch

Replace orbit with your short team name.

```bash
# Check that you are starting from main.
git branch --show-current

# Create a team branch and switch to it.
git switch -c team/orbit
```

### 2. Edit team.json

Open team.json in the Explorer. Set the name to your team's name and fill the members list with team nicknames or first names approved for sharing.

Save the file.

```bash
# See which files Git has detected as changed.
git status

# Inspect the actual changes to the team file.
git diff -- team.json
```

### 3. Commit and push

```bash
# Stage only the team registration file.
git add team.json

# Record the change with a descriptive message.
git commit -m "Register team"

# Send your current branch to your own GitHub repository.
git push -u origin team/orbit
```

Replace orbit with the same team name used when creating the branch.

### 4. Create and merge the pull request

1. Open your team's GitHub repository.
2. Click **Compare & pull request**, or use **Pull requests → New pull request**.
3. Select main as the base branch and your team branch as the compare branch.
4. Create the pull request and ask a teammate to review the changed file.
5. Click **Merge pull request** and confirm the merge.

Git combines the changes from your branch into main. Other application files remain available. If two branches have incompatible edits to the same part of a file, Git may require a conflict to be resolved.

### 5. Return to main

```bash
# Switch back to the team's main branch.
git switch main

# Download the merged version of the project.
git pull

# Confirm your branch is main.
git branch --show-current

# Display the registered crew.
cat team.json
```

**Success check:** Show your mentor the merged PR, the completed team file, and your local main branch. Collect the M1 code and keep it for M2.

**Explain it:** Why did we work on a branch before merging into main?

---

## M2. Configuration — Restore the missing settings

**Concept:** Environment variables configure an application at runtime. The same application code can run with different team names or ports.

### 1. Attempt to start the app

```bash
# Run the application to discover its missing configuration.
python app.py
```

Expected result: the application stops with a message saying PORT is missing and suggests checking for a .env file.

### 2. Create the local settings file

The .env.example file is a starting point. Copy it to a new .env file.

```bash
# Create the local environment file from the provided example.
cp .env.example .env

# Try the application with the example's settings.
python app.py
```

Expected result: the port must be a number. The sample contains the letter O where a zero should be.

Open .env, change the port value to 5000, save, and retry.

```bash
# Check whether all required settings have now been provided.
python app.py
```

Expected result: TEAM_NAME is missing.

### 3. Finish the configuration

Edit .env to contain the following two settings. Use your own team name.

```dotenv
# The port the application will listen on.
PORT=5000

# The name shown on the launch control dashboard.
TEAM_NAME=Orbit
```

Save the file and start the application.

```bash
# Start the configured Flask application.
python app.py
```

### 4. Open the application

1. Leave the terminal running. Click the **Ports** tab next to **Terminal** in the bottom panel.
2. Find port 5000, then use the **Open in Browser** icon. You can also use the notification that appears when Codespaces detects the running app.
3. The home page should display your team name.
4. Append /health to the forwarded URL in the browser. The response should be a JSON object whose status is "ok".

If needed, open a second terminal using the plus button in the terminal panel.

```bash
# Confirm the local configuration file is ignored by Git.
git check-ignore .env

# Check that the local settings are not staged or tracked.
git status
```

The .env file remains local. The repository and Docker build both exclude it.

**Success check:** Show the functioning home page, team name, health response and ignored .env file. Collect M2's code, return to the dashboard, and enter both M1 and M2 codes in their corresponding fields. Each card should turn green.

**Explain it:** Why do we keep environment settings separate from application code?

---

## M3. Docker — Package the application

**Concept:** A Docker image is a package containing your app and its runtime. A container is a running instance of that image.

### 1. Stop the local application

Press **Ctrl+C** in the terminal where Flask is running. Port 5000 must be available for Docker.

Open Dockerfile in the Explorer.

```bash
# Try building an image called mission from the current directory.
docker build -t mission .
```

Expected result: the starter Dockerfile cannot build because it has no base image.

### 2. Complete the Dockerfile

Replace its contents with the following first version. Take a moment to read every instruction.

```dockerfile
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
```

Save the Dockerfile.

```bash
# Build your completed Dockerfile into the mission image.
docker build -t mission .

# Start the image with local settings and publish port 5000.
docker run -p 5000:5000 --env-file .env mission
```

### 3. Diagnose a networking problem

Open or refresh the forwarded port 5000 URL. Even though Docker is running, the browser may display HTTP 502 or a connection error.

The app defaults to listening on 127.0.0.1. This is the container's own loopback interface. The published port needs the app to listen on an interface Docker can reach.

Stop the container with Ctrl+C. Insert the following instruction into your Dockerfile, before EXPOSE.

```dockerfile
# Listen on all container network interfaces so Docker can reach Flask.
ENV HOST=0.0.0.0
```

```bash
# Rebuild the image with the corrected network setting.
docker build -t mission .

# Run the corrected image with its runtime environment.
docker run -p 5000:5000 --env-file .env mission
```

Refresh the same forwarded page. Both the dashboard and /health should now work.

### 4. Save the Dockerfile

Leave your container running and open a second terminal to commit the Dockerfile. Your mentor can check the running app while you work.

```bash
# Review the Dockerfile changes.
git diff -- Dockerfile

# Stage only the Dockerfile.
git add Dockerfile

# Save the working container configuration in Git.
git commit -m "Containerize the application"

# Publish the commit on your team's main branch.
git push
```

**Success check:** Show the mentor the built image, running container, healthy app and committed Dockerfile. Collect the M3 code and unlock the Docker card. Then return to the terminal running the container and stop it with Ctrl+C.

**Explain it:** Why did publishing a port still produce a 502 until we changed HOST?

---

## M4. CI/CD — Install the delivery pipeline

**Concept:** Continuous Integration (CI) automatically checks code changes. Continuous Delivery (CD) automatically builds and publishes a release that can be deployed.

This mission has three parts.

### A. Create the CI workflow

Open missions/ci.yml and complete it with this workflow. It describes one job containing a sequence of automated steps.

```yaml
# Name shown on the Actions tab.
name: CI

# Define the events that start this workflow.
on:
  # Run when changes are pushed to main.
  push:
    # Limit push checks to the main branch.
    branches: [main]
  # Also validate pull requests.
  pull_request:

# Define jobs that the automated runner will execute.
jobs:
  # Name the job check.
  check:
    # Use a hosted Linux runner.
    runs-on: ubuntu-latest
    # Run these steps in order.
    steps:
      # Download the repository's code.
      - uses: actions/checkout@v7

      # Install the Python environment.
      - uses: actions/setup-python@v7
        # Provide settings for the action.
        with:
          # Use the workshop's Python version.
          python-version: "3.12"

      # Install the app's pinned dependencies.
      - run: python -m pip install -r requirements.txt

      # Run the automated tests and stop if they fail.
      - run: python -m pytest

      # Build the Docker image if the tests passed.
      - run: docker build -t mission .
```

GitHub Actions discovers workflows under .github/workflows. The file in missions is your working copy for this mission.

```bash
# Create the directory where GitHub looks for workflows.
mkdir -p .github/workflows

# Copy your completed workflow into its active location.
cp missions/ci.yml .github/workflows/ci.yml

# Stage both the source copy and the active workflow.
git add missions/ci.yml .github/workflows/ci.yml

# Save your first automated pipeline.
git commit -m "Add CI pipeline"

# Push the workflow to GitHub to trigger CI.
git push
```

Open your team's GitHub repository and click **Actions**. Open the CI run and watch each step. The workflow should finish with a green check.

### B. Introduce and repair a regression

Create a new branch to simulate an urgent change.

```bash
# Create an isolated branch for the urgent change.
git switch -c urgent-change
```

In app.py, locate the health endpoint. Change the response from the agreed status value to the faulty value "okay".

```python
# Simulate a developer accidentally changing the health API contract.
return {"status": "okay"}
```

Save the file.

```bash
# Stage the intentionally broken change.
git add app.py

# Record the urgent update.
git commit -m "Urgent health endpoint update"

# Publish the new branch and set its remote tracking branch.
git push -u origin urgent-change
```

Open a pull request from urgent-change into main. Wait for the CI check to turn red.

Open the failed check and inspect the test output. The existing test expects the JSON status "ok", while the app now returns "okay". This is a functional API test that detects a broken response contract. Git can report no merge conflicts while a test still fails.

Repair the application response in app.py.

```python
# Restore the health endpoint's original API contract.
return {"status": "ok"}
```

```bash
# Run the tests locally to confirm the repair.
python -m pytest

# Stage the repaired application.
git add app.py

# Record the fix on the same branch.
git commit -m "Fix health endpoint"

# Update the existing pull request and trigger CI again.
git push
```

Wait for the PR checks to turn green, then merge the PR on GitHub.

```bash
# Return to the team's main branch.
git switch main

# Download the repaired application and merged commits.
git pull
```

### C. Add Continuous Delivery

GitHub Container Registry (GHCR) stores Docker images that other machines can download. Your workflow will publish the image only after successful tests and builds, and only for pushes to main.

Open missions/ci.yml. Inside the check job, add permissions at the same indentation level as runs-on and steps.

```yaml
    # Limit the job's access to the repository and its package registry.
    permissions:
      # Allow the checkout action to read the source code.
      contents: read
      # Allow the job to publish a Docker image to GHCR.
      packages: write
```

Append the following under steps, immediately after the Docker build step. Preserve the indentation.

```yaml
      # Publish the image only after the earlier checks pass.
      - name: Publish Docker image
        # Publish releases from main pushes, never from a pull request.
        if: github.event_name == 'push' && github.ref == 'refs/heads/main'
        # Provide the workflow with its automatically issued GitHub token.
        env:
          # Read the token from GitHub Actions' secret context.
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        # Execute the following commands on the Linux runner.
        run: |
          # Construct a lowercase GHCR image name for this repository.
          IMAGE="ghcr.io/${GITHUB_REPOSITORY,,}:latest"
          # Authenticate without displaying the token.
          echo "$GH_TOKEN" | docker login ghcr.io -u "$GITHUB_ACTOR" --password-stdin
          # Assign the registry name to the image built earlier.
          docker tag mission "$IMAGE"
          # Upload the tested image to the registry.
          docker push "$IMAGE"
```

The token is supplied by GitHub Actions automatically. You do not need to paste a token into YAML.

```bash
# Update the active workflow with the new delivery step.
cp missions/ci.yml .github/workflows/ci.yml

# Stage the two updated workflow files.
git add missions/ci.yml .github/workflows/ci.yml

# Save the automated publishing step.
git commit -m "Add continuous delivery"

# Trigger the pipeline on main.
git push
```

Open **Actions**. Confirm the run passes and that Publish Docker image succeeds.

Open the **Packages** section of your repository, or your GitHub profile's Packages tab. The image will be listed under your team's repository name. This is your delivered application artifact.

**Success check:** Show your mentor the failed and recovered PR, green main workflow and published GHCR package. Collect your M4 code.

**Explain it:** What is the difference between testing source code, building an image, and publishing a verified release?

---

## Finale. Deploy the delivered image

You have now completed the pipeline from source code to published container image. For the finale, run the image produced by GitHub Actions.

### 1. Pull the verified release

Make sure any existing Flask process or container is stopped. Use Ctrl+C in the terminal where it is running.

```bash
# Ensure you are on the latest main branch.
git switch main

# Synchronize your copy with GitHub.
git pull

# Construct the exact image name from your Codespace's repository.
IMAGE="ghcr.io/${GITHUB_REPOSITORY,,}:latest"

# Show the image name so you can compare it to the GitHub package.
echo "$IMAGE"

# Download the image that CI/CD built and published.
docker pull "$IMAGE"
```

If the package is private and the pull is denied, ask your mentor for help with package access.

- Keep it private and authenticate to GHCR using your GitHub username and a classic personal access token with read:packages permission, if your account and organization allow token creation. In the terminal, type the token only into Docker's password prompt.
- If your mentor has approved public package visibility, you can change the **package** visibility from its Package settings. Public images can be pulled anonymously. The image includes the project files, so share only team information intended for public access.

```bash
# If needed, sign in to GHCR using your GitHub username and read-only package token.
docker login ghcr.io

# Retry the package download after authenticating.
docker pull "$IMAGE"
```

### 2. Launch the verified application

First, start the delivered image normally to enter the M4 code if you have not already done so.

```bash
# Start the published image without the final launch code.
docker run -p 5000:5000 --env-file .env "$IMAGE"
```

Return to the forwarded port and enter the M4 code. The dashboard should show 4 / 4 stages unlocked and tell you that the finale is ready. Stop the container with Ctrl+C.

Combine the four mentor-provided words in mission order, with hyphens between them. Keep the code within your team. You can enter it securely in the terminal without putting it in the repository.

```bash
# Store your team's assembled code in a temporary shell variable without displaying it.
read -r -s -p "Enter final launch code: " LAUNCH_CODE

# Move the terminal cursor to the next line after entering the code.
echo

# Run the exact image from GHCR with local settings and the provided launch code.
docker run -p 5000:5000 --env-file .env -e LAUNCH_CODE="$LAUNCH_CODE" "$IMAGE"
```

Open port 5000 in the same browser. The green Deployed screen should appear with your team's name. All four stages should be unlocked.

If the frontend's previously earned codes are not visible, check that you are using the right team and forwarded URL. M4 may be entered on the dashboard as soon as the app is running. The final valid launch code also unlocks the full celebration screen.

When finished, stop the container using Ctrl+C.

```bash
# Remove the temporary launch variable from the current shell.
unset LAUNCH_CODE
```

**Final success check:** Show your mentor the Deployed screen, the published package and the green CI/CD run.

---

## Debrief. Where would a real hosting service fit?

What you built:

Git commit → CI checks → Docker image → GHCR delivery → running release in Codespaces.

Codespaces is your temporary cloud environment. Its forwarded URL is available while the Codespace and app are running. By default, a private port requires GitHub authorization.

In a production-style workflow, an independent hosting platform could pull the image or deploy the verified source and provide its own public URL. Platforms such as Google Cloud Run can host container images, and platforms such as Vercel support deployment of compatible web applications. A platform that automatically deploys every successful release would add Continuous Deployment to the pipeline.

This workshop ends with the running image in Codespaces. No separate hosting platform or payment setup is required for this final step. When the workshop ends, stop your Codespace from the GitHub Codespaces dashboard.

### Optional bonus

Move the test from missions/bonus/test_config.py into tests and run pytest locally. It passes with your .env file but depends on configuration that CI does not have. Open a PR and observe the failure, then fix the test so it receives settings explicitly and passes in both environments.

## Quick troubleshooting

| Symptom | What to check |
| --- | --- |
| Missing PORT | Is .env present and saved? |
| PORT must be a number | Is the letter O still present? |
| Missing TEAM_NAME | Is the team name configured in .env? |
| No build stage | Does the Dockerfile begin with a FROM instruction? |
| Port already in use | Stop the earlier Flask process or container. |
| HTTP 502 after Docker starts | Check that Flask listens on all container interfaces and the image was rebuilt. |
| No workflow appears | Check the active workflow path, commit and push. |
| CI fails | Open the failing step's logs and read the first failing assertion or command. |
| Publishing fails | Check packages: write permission, event type, package name and organization policies. |
| Pull denied | Check image visibility or authenticate with package read access. |
| Progress doesn't appear | Use the same browser, team name and forwarded URL, then enter the mentor's codes. |

## Official references

- [GitHub Codespaces quickstart](https://docs.github.com/en/codespaces/quickstart)
- [Forwarding ports in Codespaces](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace)
- [GitHub Container Registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)
- [GitHub Actions checkout](https://github.com/actions/checkout)
- [GitHub Actions setup-python](https://github.com/actions/setup-python)
