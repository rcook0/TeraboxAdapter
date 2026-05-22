import os
import subprocess

def clone_or_pull(repo_url, destination):
    if not os.path.exists(destination):
        subprocess.run(["git", "clone", repo_url, destination], check=True)
    else:
        subprocess.run(["git", "-C", destination, "pull", "--ff-only"], check=True)
