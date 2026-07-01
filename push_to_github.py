import os
import subprocess
import sys
import urllib.request
import json
import urllib.error

def main():
    print("=== IdeaFlow GitHub Push Helper ===")
    print("Due to GitHub security policies, password authentication is disabled.")
    print("You must use a Personal Access Token (PAT) to push.")
    print("To get one, visit: https://github.com/settings/tokens")
    print("Make sure to check the 'repo' scope when creating it.")
    print("")

    token = input("Enter your GitHub Personal Access Token (PAT): ").strip()
    if not token:
        print("Error: Token cannot be empty.")
        sys.exit(1)

    repo_name = input("Enter the GitHub repository name [ideaflow]: ").strip() or "ideaflow"
    
    # 1. Create the repository on GitHub via API
    print("\nAttempting to create repository on GitHub...")
    url = "https://api.github.com/user/repos"
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
        "Content-Type": "application/json",
        "User-Agent": "IdeaFlow-Setup-Script"
    }
    data = {
        "name": repo_name,
        "description": "IdeaFlow - Capture, organize, and track your creative ideas in a sleek workspace.",
        "private": False
    }
    
    req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers, method='POST')
    try:
        with urllib.request.urlopen(req) as response:
            res_data = json.loads(response.read().decode('utf-8'))
            print(f"Success! Created repository: {res_data['html_url']}")
    except urllib.error.HTTPError as e:
        res_body = e.read().decode('utf-8')
        if e.code == 422 and "already exists" in res_body:
            print("Repository already exists on GitHub. Proceeding to push...")
        else:
            print(f"GitHub API Error ({e.code}): {res_body}")
            print("We will attempt to push anyway, assuming the repository exists.")
    except Exception as e:
        print(f"Connection Error: {e}")
        print("We will attempt to push anyway...")

    # 2. Push to GitHub
    print("\nPushing code to GitHub...")
    remote_url = f"https://{token}@github.com/yashh1220/{repo_name}.git"
    try:
        subprocess.run(["git", "push", "--force", remote_url, "main"], check=True)
        print("\n=== Success! Your code is now live on GitHub! ===")
    except subprocess.CalledProcessError as e:
        print(f"\nError: Failed to push to GitHub. Details: {e}")

if __name__ == "__main__":
    main()
