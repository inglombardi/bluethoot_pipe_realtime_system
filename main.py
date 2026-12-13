"""
 =================================================================
 |	Author	of	the	Project	-	Engineer	Nicola	Lombardi	|
 =================================================================
 |	MSc.	in	Telecommunications	and	Internet	of	Things	|
 |	Telecommunications Engineering    	|	SW HW	ENGINEER	|

 |Professional	Profile
 |		it.linkedin.com/in/nicola-lombardi-09046b205


=============================
Main application entry point.
=============================

This script imports and launches the interactive Command Line Interface (CLI)
defined in project_cli.py.

"""
import sys
from CLI import ProjectCLI # Import the CLI class

def main():
    """
    Initializes and runs the Project CLI loop.
    """
    cli_instance = ProjectCLI()
    try:
        cli_instance.cmdloop()
    except KeyboardInterrupt:
        print("\n\n[INFO] Keyboard Interrupt detected (Ctrl+C).")
        cli_instance.do_quit("")
        sys.exit(0)

if __name__ == '__main__':
    main()