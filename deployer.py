import os
import shutil

REPO_DIR = "repos/repo"
NGINX_DIR = "/var/www/html"

def clone_repo(repo_url):

    if os.path.exists(REPO_DIR):
        shutil.rmtree(REPO_DIR)

    os.makedirs("repos", exist_ok=True)

    os.system(f"git clone {repo_url} {REPO_DIR}")

    print("Repository cloned.")


def deploy_site(site_path):

    # clear nginx folder
    for item in os.listdir(NGINX_DIR):

        path = os.path.join(NGINX_DIR, item)

        if os.path.isfile(path):
            os.remove(path)

        elif os.path.isdir(path):
            shutil.rmtree(path)

    # copy new site
    shutil.copytree(site_path, NGINX_DIR, dirs_exist_ok=True)

    print("Website deployed to nginx.")
