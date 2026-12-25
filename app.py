import hashlib
import os

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, url_for

CODE_HASH = "1c070c1019060dfff0be942dda207a436ef87c83951f2e4f752480cfe3b03288"
MISSION_HASHES = {
    "1": "3053677e4333a96b20ed76c662bca07fb2e1ce059479170139209356787da09c",
    "2": "39e1775d82d2eb9cf0d2862d6e2d59c5b7a1e85c543d89a8fe0594b51115f427",
    "3": "94ee059335e587e501cc4bf90613e0814f00a7b08bc7c648fd865a2af6a22cc2",
    "4": "ddeaded8ad8e44933f39e672a8886d49ba10738d78bde119b2fe7c3c25fdc4d4",
}


def code_matches(code, expected_hash):
    return hashlib.sha256(code.encode()).hexdigest() == expected_hash

def create_app(settings):
    app = Flask(__name__)
    team = settings["TEAM_NAME"]
    code = settings.get("LAUNCH_CODE", "")
    deployed = code_matches(code, CODE_HASH)
    team_key = hashlib.sha256(team.encode()).hexdigest()[:12]

    def cookie_name(mission):
        return f"mission_{team_key}_{mission}"

    def unlocked_missions():
        return [
            mission for mission, expected in MISSION_HASHES.items()
            if deployed or code_matches(request.cookies.get(cookie_name(mission), ""), expected)
        ]

    @app.route("/", methods=["GET", "POST"])
    def home():
        error = None
        active_mission = None
        if request.method == "POST":
            active_mission = request.form.get("mission", "")
            word = request.form.get("code", "").strip().upper()
            expected = MISSION_HASHES.get(active_mission)
            if expected and code_matches(word, expected):
                response = redirect(url_for("home") + "#missions-title", code=303)
                # Workshop words are kept in this browser for the duration of the event.
                response.set_cookie(cookie_name(active_mission), word, max_age=86400,
                                    httponly=True, samesite="Lax", secure=request.is_secure)
                return response
            error = "Incorrect mission code. Try again."

        return render_template(
            "home.html", team=team, deployed=deployed,
            unlocked=unlocked_missions(), error=error, active_mission=active_mission,
        ), 400 if error else 200

    @app.get("/health")
    def health():
        return {"status": "okay"}

    return app


def read_settings():
    load_dotenv(override=False)
    settings = dict(os.environ)
    port = settings.get("PORT")
    if not port:
        raise ValueError("PORT is missing. Check that you have a .env file.")
    try:
        settings["PORT"] = int(port)
    except ValueError:
        raise ValueError("PORT must be a number.") from None
    if not settings.get("TEAM_NAME", "").strip():
        raise ValueError("TEAM_NAME is missing.")
    if not 1 <= settings["PORT"] <= 65535:
        raise ValueError("PORT must be between 1 and 65535.")
    settings.setdefault("HOST", "127.0.0.1")
    return settings


if __name__ == "__main__":
    try:
        settings = read_settings()
    except ValueError as error:
        raise SystemExit(str(error)) from None
    create_app(settings).run(host=settings["HOST"], port=settings["PORT"])
