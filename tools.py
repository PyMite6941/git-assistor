# Modules for functionality
import argparse
import subprocess


def run_git(cmd, verbose=False):
    if verbose:
        print(f"[VERBOSE] git {' '.join(cmd)}")
    result = subprocess.run(["git"] + cmd, capture_output=True, text=True)
    if verbose and result.stdout:
        print(f"[VERBOSE] {result.stdout.strip()}")
    return result

parser = argparse.ArgumentParser(description="Git Assistor CLI")
parser.add_argument("--init", help="Initialize a new Git repository", action="store_true")
parser.add_argument("--clone", help="Clone an existing Git repository", action="store_true")
parser.add_argument("--add", help="Add files to staging area", action="store_true")
parser.add_argument("--commit", help="Commit changes", action="store_true")
parser.add_argument("--commit-message", help="Commit message for the commit operation")
parser.add_argument("--push", help="Push changes to remote repository", action="store_true")
parser.add_argument("--pull", help="Pull changes from remote repository", action="store_true")
parser.add_argument("--repo-name", help="Name of the repository")
parser.add_argument("--verbose", "-v", help="Enable verbose output", action="store_true")
args = parser.parse_args()

if args.init:
    if not args.repo_name:
        print("Error: --repo-name is required for initializing a repository.")
    else:
        result = run_git(["init", args.repo_name], args.verbose)
        if result.stdout:
            print(result.stdout.strip())

if args.clone:
    if not args.repo_name:
        print("Error: --repo-name is required for cloning a repository.")
    else:
        result = run_git(["clone", args.repo_name], args.verbose)
        if result.stdout:
            print(result.stdout.strip())
        if result.stderr:
            print(result.stderr.strip())

if args.add:
    result = run_git(["add", "."], args.verbose)
    if result.stderr and "warning" not in result.stderr.lower():
        print(result.stderr.strip())
    else:
        print("Files added to staging area.")

if args.commit:
    if not args.commit_message:
        print("Error: --commit-message is required for committing changes.")
    else:
        result = run_git(["commit", "-m", args.commit_message], args.verbose)
        if result.stdout:
            print(result.stdout.strip())
        if result.stderr:
            print(result.stderr.strip())

if args.push:
    result = run_git(["push"], args.verbose)
    if result.stdout:
        print(result.stdout.strip())
    if result.stderr:
        print(result.stderr.strip())

if args.pull:
    result = run_git(["pull"], args.verbose)
    if result.stdout:
        print(result.stdout.strip())
    if result.stderr:
        print(result.stderr.strip())

if not any([args.init, args.clone, args.add, args.commit, args.push, args.pull]):
    print("No valid options provided. Use --help for usage information.")