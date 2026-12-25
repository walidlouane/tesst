# M4 — Install the delivery pipeline (30 min)

An urgent change is coming from the product team.
Set up automatic checks before it reaches main.

## Concept
Continuous integration (CI) runs checks automatically after changes. Continuous delivery (CD) publishes a verified image that is ready to deploy.

## Tasks
1. Complete the workflow in `missions/ci.yml` using GitHub Actions documentation.
2. Copy it to `.github/workflows/ci.yml`. Commit and push to main.
3. Open the Actions tab and check the run.
4. On a new branch, change the /health response's status value to `okay`.
5. Commit and push. Open a pull request to main and observe the failed check.
6. Fix the application code so it meets the health contract. Commit and push to the same branch.
7. When the checks are green, merge the PR and pull main locally.
8. Extend the workflow to publish the verified Docker image to GitHub Container Registry on pushes to main. Follow the participant guide's M4 Part C.

## Success check
Show the green workflow on main, the pull request history with a failed check followed by a passing check, and the published GHCR package.
