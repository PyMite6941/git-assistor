# Modules for functionality
import subprocess
import sys
# Modules for style
import questionary
from rich.console import Console
from rich.panel import Panel

console = Console()
verbose = "--verbose" in sys.argv or "-v" in sys.argv

while True:
    console.print(Panel("Welcome to Git Assistor! Please choose an option:", style="bold green"))
    choice = questionary.select(
        "Select an option:",
        choices=[
            "1. Initialize a new Git repository",
            "2. Clone an existing Git repository",
            "3. Add files to staging area",
            "4. Commit changes",
            "5. Push changes to remote repository",
            "6. Pull changes from remote repository",
            "7. Exit"
        ],
        pointer=">",
        style=questionary.Style([
            ("pointer","fg:#00ff00 bold"),
            ("answer","fg:#00ff00 bold"),
            ("question","bold"),
        ])
    ).ask()
    if choice == "1. Initialize a new Git repository":
        repo_name = questionary.text("Enter the name of the new repository:").ask()
        console.print("[bold magenta]Initializing a new Git repository ...[/bold magenta]")
        cmd = ["python","tools.py","--init","--repo-name",repo_name]
        if verbose:
            cmd.append("--verbose")
            console.print(f"[dim]Running: {' '.join(cmd)}[/dim]")
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.stdout:
            console.print(result.stdout.strip(), style="bold green")
        if result.stderr:
            console.print(result.stderr.strip(), style="bold red")
    elif choice == "2. Clone an existing Git repository":
        repo_name = questionary.text("Enter the URL of the repository to clone:").ask()
        console.print("[bold magenta]Cloning the Git repository ...[/bold magenta]")
        cmd = ["python","tools.py","--clone","--repo-name",repo_name]
        if verbose:
            cmd.append("--verbose")
            console.print(f"[dim]Running: {' '.join(cmd)}[/dim]")
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.stdout:
            console.print(result.stdout.strip(), style="bold green")
        if result.stderr:
            console.print(result.stderr.strip(), style="bold red")
    elif choice == "3. Add files to staging area":
        console.print("[bold magenta]Adding files to staging area ...[/bold magenta]")
        cmd = ["python","tools.py","--add"]
        if verbose:
            cmd.append("--verbose")
            console.print(f"[dim]Running: {' '.join(cmd)}[/dim]")
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.stdout:
            console.print(result.stdout.strip(), style="bold green")
        if result.stderr:
            console.print(result.stderr.strip(), style="bold red")
    elif choice == "4. Commit changes":
        commit_message = questionary.text("Enter commit message:").ask()
        console.print("[bold magenta]Committing changes ...[/bold magenta]")
        cmd = ["python","tools.py","--commit","--commit-message",commit_message]
        if verbose:
            cmd.append("--verbose")
            console.print(f"[dim]Running: {' '.join(cmd)}[/dim]")
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.stdout:
            console.print(result.stdout.strip(), style="bold green")
        if result.stderr:
            console.print(result.stderr.strip(), style="bold red")
    elif choice == "5. Push changes to remote repository":
        console.print("[bold magenta]Pushing changes to remote repository ...[/bold magenta]")
        cmd = ["python","tools.py","--push"]
        if verbose:
            cmd.append("--verbose")
            console.print(f"[dim]Running: {' '.join(cmd)}[/dim]")
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.stdout:
            console.print(result.stdout.strip(), style="bold green")
        if result.stderr:
            console.print(result.stderr.strip(), style="bold red")
    elif choice == "6. Pull changes from remote repository":
        console.print("[bold magenta]Pulling changes from remote repository ...[/bold magenta]")
        cmd = ["python","tools.py","--pull"]
        if verbose:
            cmd.append("--verbose")
            console.print(f"[dim]Running: {' '.join(cmd)}[/dim]")
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.stdout:
            console.print(result.stdout.strip(), style="bold green")
        if result.stderr:
            console.print(result.stderr.strip(), style="bold red")
    elif choice == "7. Exit":
        console.print("Exiting Git Assistor. Goodbye!", style="bold red")
        break