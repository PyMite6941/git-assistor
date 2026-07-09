# Modules for functionality
import argparse
import subprocess

while True:
    parser = argparse.ArgumentParser(description="Git Assistor CLI")
    parser.add_argument("--init", help="Initialize a new Git repository", action="store_true")
    parser.add_argument("--clone", help="Clone an existing Git repository", action="store_true")
    parser.add_argument("--add", help="Add files to staging area", action="store_true")
    parser.add_argument("--commit", help="Commit changes", action="store_true")
    parser.add_argument("--commit-message", help="Commit message for the commit operation")
    parser.add_argument("--push", help="Push changes to remote repository", action="store_true")
    parser.add_argument("--pull", help="Pull changes from remote repository", action="store_true")
    parser.add_argument("--repo-name", help="Name of the repository")
    args = parser.parse_args()
    
    if args.init:
        if not args.repo_name:
            print("Error: --repo-name is required for initializing a repository.")
        else:
            result = subprocess.run(["git", "init", args.repo_name])
            print(result)

    if args.clone:
        if not args.repo_name:
            print("Error: --repo-name is required for cloning a repository.")
        else:
            result = subprocess.run(["git", "clone", args.repo_name])
            print(result)

    if args.add:
        result = subprocess.run(["git", "add", "."])
        print(result)

    if args.commit:
        if not args.repo_name:
            print("Error: --repo-name is required for committing changes.")
        else:
            result = subprocess.run(["git", "commit", "-m", args.commit_message])
            print(result)

    if args.push:
        result = subprocess.run(["git", "push"])
        print(result)

    if args.pull:
        result = subprocess.run(["git", "pull"])
        print(result)

    if not any([args.init, args.clone, args.add, args.commit, args.push, args.pull]):
        print("No valid options provided. Use --help for usage information.")