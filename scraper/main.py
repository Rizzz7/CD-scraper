import os
import sys


def _ensure_repo_root():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if repo_root not in sys.path:
        sys.path.insert(0, repo_root)


def main():
    _ensure_repo_root()
    from scripts.scrape import main as scrape_main
    scrape_main()


if __name__ == "__main__":
    main()

