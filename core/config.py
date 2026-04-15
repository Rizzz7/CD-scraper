import os

from dotenv import load_dotenv


load_dotenv()


def get_env(key, default=None, required=False):
    value = os.getenv(key, default)
    if required and (value is None or value == ""):
        raise RuntimeError(f"{key} must be set")
    return value

