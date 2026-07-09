# Modules for functionality
import subprocess
# Modules for style
import questionary
from rich.console import Console
from rich.panel import Panel

console = Console()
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
        result = subprocess.run(["python","tools.py","--init","--repo-name",repo_name],capture_output=True,text=True)
        console.print(result, style="bold green")
    elif choice == "2. Clone an existing Git repository":
        repo_name = questionary.text("Enter the URL of the repository to clone:").ask()
        console.print("[bold magenta]Cloning the Git repository ...[/bold magenta]")
        result = subprocess.run(["python","tools.py","--clone","--repo-name",repo_name],capture_output=True,text=True)
        console.print(result, style="bold green")
    elif choice == "3. Add files to staging area":
        console.print("[bold magenta]Adding files to staging area ...[/bold magenta]")
        result = subprocess.run(["python","tools.py","--add"],capture_output=True,text=True)
        console.print(result, style="bold green")
    elif choice == "4. Commit changes":
        commit_message = questionary.text("Enter commit message:").ask()
        console.print("[bold magenta]Committing changes ...[/bold magenta]")
        result = subprocess.run(["python","tools.py","--commit","--commit-message",commit_message],capture_output=True,text=True)
        console.print(result, style="bold green")
    elif choice == "5. Push changes to remote repository":
        console.print("[bold magenta]Pushing changes to remote repository ...[/bold magenta]")
        result = subprocess.run(["python","tools.py","--push"],capture_output=True,text=True)
        console.print(result, style="bold green")
    elif choice == "6. Pull changes from remote repository":
        console.print("[bold magenta]Pulling changes from remote repository ...[/bold magenta]")
        result = subprocess.run(["python","tools.py","--pull"],capture_output=True,text=True)
        console.print(result, style="bold green")
    elif choice == "7. Exit":
        console.print("Exiting Git Assistor. Goodbye!", style="bold red")
        break