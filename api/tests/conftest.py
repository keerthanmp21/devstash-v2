import os

# Set before any `app` import so get_settings() never reads a developer's real environment.
os.environ["ENVIRONMENT"] = "test"
