import os

# Read at start-up from the environment (a secret store in production); never written in code.
MODEL_URL = os.environ.get("TRIAGE_MODEL_URL", "https://models.internal.example/v1")
TRIAGE_API_KEY = os.environ.get("TRIAGE_API_KEY", "")
