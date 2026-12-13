#!/usr/bin/env python3
import subprocess
import logging
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def display_tree():
    """Display the directory tree of the current project."""
    logging.info("Displaying project structure...")

    command = ["tree"]
    use_shell = False

    if sys.platform == "win32":
        # On Windows, 'tree' is a built-in shell command (CMD/PowerShell)
        # and must be executed with shell=True
        use_shell = True
        # We can specify tree parameters, such as /F for files
        command = ["tree"] # Tree on Windows uses the syntax /parameter

    elif sys.platform.startswith("linux"):
        # On Linux/WSL, 'tree' is a standard executable and does not use the shell
        command = ["tree"]

    try:
        # Run the command. check=True raises an error if the command fails.
        result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True,
        shell=use_shell # We use shell=True only on Windows
        )
        print(result.stdout)
        logging.info("Project structure displayed successfully.")

    except FileNotFoundError:
        # This will only be raised if the 'tree' executable (Linux/WSL) is not found
        logging.error("The 'tree' command is not installed on this system.")

if __name__ == "__main__":
    display_tree()
