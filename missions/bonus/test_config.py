from dotenv import load_dotenv
import os


def test_team_is_configured():
    load_dotenv()
    assert os.getenv("TEAM_NAME")
