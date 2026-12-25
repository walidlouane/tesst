# M2 — Restore configuration (15 min)

The app is here, but its launch settings are missing.
Recover the settings needed to start it.

## Concept
Environment variables let the same code run with different settings. A local .env file can hold settings for your own run.

## Tasks
1. Try starting the app with `python app.py`.
2. Create a local `.env` from the provided example.
3. Use the app's error messages to get it running on port 5000 with your team's name.
4. Open the forwarded port and visit the home page and /health.
5. Check Git status before continuing.

## Success check
Show your team name on the home page, a healthy response, and a Git status with no local configuration file staged or tracked.
