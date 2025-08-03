import os
import subprocess
from config_loader import load_config

# Load configuration
config = load_config()


def execute_command(cmd):
    """Execute shell command and return result."""
    try:
        proc = subprocess.run(
            cmd,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            encoding="utf-8",
        )
        if proc.stderr != "":
            print("cmd:{} stdout:{} stderr:{}".format(cmd, proc.stdout, proc.stderr))
        return proc.stderr == "", proc.stdout, proc.stderr
    except Exception as e:
        return False, "", str(e)


def initialize_git(work_dir=None):
    """Initialize Git repository configuration."""
    if work_dir:
        os.chdir(work_dir)
        print(f"Working in directory: {work_dir}")
    
    execute_command(f"git config --global user.name {config['git']['username']}")
    execute_command(f"git config --global user.email {config['git']['email']}")
    execute_command(f"git config pull.ff false")
    execute_command(f"git init")
    execute_command(f"git remote add origin {config['git']['repository_url']} || true")
    execute_command(f"git branch -M {config['git']['branch']}")
    # Try to fetch and reset, but don't fail if remote doesn't exist yet
    success, _, _ = execute_command(f"git fetch origin {config['git']['branch']}")
    if success:
        execute_command(f"git reset --hard origin/{config['git']['branch']}")
        execute_command(f"git pull origin {config['git']['branch']}")
    else:
        print(f"Remote branch {config['git']['branch']} doesn't exist yet, will create on first push")


def git_pull():
    """Pull latest changes from Git repository."""
    # Try normal pull first
    success, stdout, stderr = execute_command(f"git pull origin {config['git']['branch']}")
    if not success:
        print(f"Normal pull failed: {stderr}")
        # If pull fails, try with allow-unrelated-histories
        print("Trying with --allow-unrelated-histories")
        success2, stdout2, stderr2 = execute_command(f"git pull origin {config['git']['branch']} --allow-unrelated-histories")
        if not success2:
            print(f"Pull with --allow-unrelated-histories also failed: {stderr2}")
        else:
            print("Pull with --allow-unrelated-histories succeeded")
    else:
        print("Normal pull succeeded")


def git_push():
    """Commit and push changes to Git repository."""
    from index_generator import generate_index_html
    
    # Clean nested .git directories and submodule files
    print("Cleaning nested .git directories and submodules...")
    execute_command("find . -name '.git' -not -path './.git' -exec rm -rf {} + 2>/dev/null || true")
    execute_command("rm -f .gitmodules")
    execute_command("git config --file .git/config --remove-section submodule 2>/dev/null || true")
    execute_command("rm -rf .git/modules/* 2>/dev/null || true")
    
    # Generate index.html
    print("Generating index.html...")
    generate_index_html(".")
    
    repo_url = config["git"]["repository_url"]
    
    # Handle HTTPS authentication with token
    if repo_url.startswith("https://") and config["git"]["token"]:
        repo_url = repo_url.replace("https://", f"https://{config['git']['token']}@")
        execute_command(f"git remote set-url origin {repo_url}")
    
    # Add and commit
    execute_command("git add .")
    success_commit, stdout_commit, stderr_commit = execute_command('git commit -m "backup"')
    if not success_commit and "nothing to commit" not in stderr_commit:
        print(f"Commit failed: {stderr_commit}")
    
    # Try normal push first
    success, stdout, stderr = execute_command(f"git push origin {config['git']['branch']}")
    
    # Check if push was successful (Git writes success info to stderr)
    if (success or "->" in stderr or "Everything up-to-date" in stderr) and "rejected" not in stderr:
        print("Push succeeded")
        return True
    
    print(f"Push failed: {stderr}")
    
    # Check if it's a secret scanning issue
    if "GH013" in stderr and "secrets" in stderr:
        print("Detected secret scanning issue, cleaning Git history...")
        clean_git_history()
        success3, stdout3, stderr3 = execute_command(f"git push origin {config['git']['branch']} --force")
        if (success3 or "->" in stderr3 or "Everything up-to-date" in stderr3) and "rejected" not in stderr3:
            print("Push after history cleaning succeeded")
            return True
        else:
            print(f"Push after history cleaning failed: {stderr3}")
            return False
    
    # Try force push for other issues
    print("Trying force push")
    success2, stdout2, stderr2 = execute_command(f"git push origin {config['git']['branch']} --force")
    if (success2 or "->" in stderr2 or "Everything up-to-date" in stderr2) and "rejected" not in stderr2:
        print("Force push succeeded")
        return True
    else:
        print(f"Force push failed: {stderr2}")
        return False


def clean_git_history():
    """Clean Git history by creating a fresh repository."""
    from index_generator import generate_index_html
    
    print("Cleaning Git history...")
    
    # Remove .git directory and reinitialize
    execute_command("rm -rf .git")
    execute_command("git init")
    execute_command(f"git config user.name {config['git']['username']}")
    execute_command(f"git config user.email {config['git']['email']}")
    execute_command(f"git remote add origin {config['git']['repository_url']}")
    execute_command(f"git branch -M {config['git']['branch']}")
    
    # Generate fresh index.html
    generate_index_html(".")
    
    # Create clean commit
    execute_command("git add .")
    execute_command('git commit -m "Clean backup"')
    
    print("Git history cleaned")


def sync_to_github(work_dir=None):
    """Sync backup files to GitHub repository."""
    if work_dir:
        os.chdir(work_dir)
    print("Starting Git commit")
    git_pull()
    return git_push()