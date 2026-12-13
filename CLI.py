"""
@author:	Nicola	Lombardi	-	Hardware, Software and Firmware Engineer
 This	script	is	created	to	solve	a Coding Challenge

  =================================================================
 |	Author	of	the	Project	-	Engineer	Nicola	Lombardi	|
 =================================================================
 |	MSc.	in	Telecommunications	and	Internet	of	Things	|
 |	Telecommunications Engineering    	|	SW HW	ENGINEER	|

=======================================================================================
IMPORTANT NOTE ABOUT THE 'cmd.Cmd' LIBRARY!
-------------------------------------------------------------------
Every command method (i.e., every function starting with 'do_')
MUST accept exactly two positional arguments, even if the second is not used:

1. self: The instance of the class.
2. line (or arg): A string containing all the text typed by the user after the command name.

Example: For the 'do_compile' command, the correct syntax is:
def do_compile(self, line): ...
Ignoring 'line' causes a 'TypeError'.
=======================================================================================


 ===============
 --- EXAMPLE ---
 ===============

    Welcome to ProjectCLI. Type "help" or "?" for available commands.
    BASH >> run_pipeline
    Starting the entire pipeline...
    Compilation of aoa_to_1d completed successfully.
    ... (internal log messages)
    Pipeline completed. Results in output.csv.
    BASH >> run_tests
    Starting the entire test suite (requires WSL/Linux environment)...
    ... (output from test_pipe.py)
    ALL TESTS PASSED successfully!
    Starting cleanup of temporary files...
    Cleanup completed.


    ProjectCLI >> compile
    Compilation of aoa_to_1d completed successfully.


    ProjectCLI >> run_median_filter 500
    Executing median_filter.py with TIME_WINDOW=500 ms
    median_filter.py started in the background. It will read from output_pipe_aoa.fifo.


    ProjectCLI >> run_aoa_to_1d 1.8
    Executing ./aoa_to_1d with H_ANCHOR=1.8
    ./aoa_to_1d started in the background. It will wait for data in input_pipe.fifo.


    ProjectCLI >> run_test_pipe
    Starting test_pipe.py...
    ...
    TEST_PIPE.PY COMPLETED.
    Starting cleanup of temporary files...
    Cleanup completed.

"""

# Needed Library
import cmd                                                          # Used to inherit from Cmd class to override methods (customization)
import logging                                                      # Used to trace event using logs (red on display)
import os                                                           # Used to compute paths
import subprocess                                                   # Used to create a subprocess and connect the pipeline
import shlex                                                        # Used to correctly handle arguments for subprocess

# Logical constant
from constant import *                                              # Constant import

# Function Pointers
from pipeline import compile_c_program, pipeline_called, cleanup_files

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class ProjectCLI(cmd.Cmd):
    """
    Command Line Interface for managing the data processing pipeline
    and the test suite.
    """
    prompt = prompt

    # --- ADDED COPYRIGHT HEADER TO INTRO ---
    intro = (
        f"\n"
        f"======================================================================================\n"
        f"| REAL TIME BLE TRACKER SYSTEM CLI - Version 1.0                                      |\n"
        f"| Copyright (c) {datetime.datetime.now()}     Nicola Lombardi. All Rights Reserved.  |\n"
        f"| nicola.lombardi@enginium.eu - Dr. Ing. Nicola Lombardi                              |\n"
        f"| Senior Python Developer & RD Test and Quality Engineer                              |\n"
        f"| IoT & Telco Specialist | Cost Saving project Coordinator                            |\n"
        f"======================================================================================\n"
        f"\n"
        f"Welcome to ProjectCLI. Type \"help\" or \"?\" for available commands.\n"
    )
    intro = intro

    # ---------------------------------------


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.current_directory = os.getcwd()
        self.PIPE_INPUT = "input_pipe.txt" if USE_FILES else "input_pipe.fifo"
        self.PIPE_AOA = "output_pipe_aoa.txt" if USE_FILES else "output_pipe_aoa.fifo"
        self.PIPE_FILTER = "output_pipe_filter.txt" if USE_FILES else "output_pipe_filter.fifo"

    # Pre-loop methods
    def preloop(self):
        """
        Executed once before the command loop starts.
        Provides critical setup instructions and system overview.
        """
        # --- 1. SETUP INSTRUCTIONS ---
        print("\n" + "=" * 80)
        print("                 PROJECT INITIALIZATION AND SETUP CHECK")
        print("=" * 80)
        print("Before running any command, especially on Windows, you MUST ensure")
        print("the Linux/WSL environment is properly prepared and activated.")
        print("\nSETUP GUIDE:")
        print("1. **ACTIVATE LINUX/WSL SESSION:** Open a WSL/Ubuntu terminal.")
        print("2. **NAVIGATE TO PROJECT PATH:** Ensure you are in the correct directory.")
        print("   (e.g., C:\\Users\\... translates to /mnt/c/Users/... in WSL)")
        print("3. **EXECUTE SETUP SCRIPT:** Run the following commands in the WSL terminal:")
        print(f"   > chmod +x setup_linux.sh")
        print(f"   > ./setup_linux.sh")
        print("   This installs the necessary compiler (GCC), Python libraries (Pandas),")
        print("   and utilities (tree, dos2unix).\n")

        # --- 2. ARCHITECTURE OVERVIEW ---
        print("SYSTEM ARCHITECTURE OVERVIEW (End-to-End Pipeline):")
        print("----------------------------------------------------------------------")
        print("--- Higher Level (Control & Testing) ---------------------------------")
        print(f"### CLI: complete automation and test of single unit of the integrated system")
        print(f"### BASH: run_all.sh ----------> the automation of the whole process")
        print(f"### Python: test_pipe.py ------> the implementation of the test plan for pipeline.py")
        print(f"### Python: pipeline.py -------> the real 'main' (Orchestrates IPC and processes)")
        print(f"### Python: median_filter.py --> Preprocessing phase #2 (Data Filtering)")
        print(f"### C    : aoa_to_1d.c ------> Preprocessing phase #1 (AoA to 1D Calculation)")
        print("--- Lower Level (Core Logic) -----------------------------------------")
        print("----------------------------------------------------------------------\n")

        # Call the base class preloop (optional, but good practice)
        super().preloop()




    # During-loop methods

    # --- helper method not included in the HELP info ---

    def _scanning(self) -> list:
        """ The first helper for do_manual """
        #no_cmds = ['do_quit', 'do_exit']
        all_cmds = [attr[3::]
                    for attr in dir(self)
                    if attr.startswith("do_")]
        return all_cmds


    def _manual(self, line):
        """ The second helper for do_manual
        :param line: expected cmd -> do_manual
        :return: none
        """
        cmds_list = self._scanning()
        print("\n" + "=" * 50)
        print(" Complete commands list - manual".center(50, '='))
        print("=" * 50 + "\n")
        print(cmds_list)
        cmds_list = sorted(cmds_list)
        for idx, cmd in enumerate(cmds_list):
            temp_name = str(cmds_list[idx])
            intro = (
                f"\n"
                f"======================================================================================\n"
                f"| Function: '  {temp_name} '  - Version 1.0                                            |\n"
                f"| Manual instructions  {datetime.datetime.now()}                                    |\n"
                f"======================================================================================\n"
                f"\n"
            )
            print(intro)
            self.onecmd("help " + cmd)
            print("-" * 50)
        print("\n" + "=" * 50)

    def _execute_linux_command(self, command_parts, error_msg):
        """Prepares and executes a command, routing through WSL if on Windows.

        This function handles blocking operations like compilation or running tests
        that require a Linux environment (like Bash, GCC, or python3 in WSL).
        """

        # Determine the execution command based on the environment
        if os.name == 'nt' and 'WSL_DISTRO_NAME' not in os.environ:
            # We are on Windows (os.name == 'nt') and not already inside WSL.
            # Prepend 'wsl' to the command list to run it inside the WSL subsystem.
            full_command = ["wsl"] + command_parts
            logging.debug("Executing via WSL...")
        else:
            # Already inside Linux/WSL or non-Windows OS, run command directly.
            full_command = command_parts
            logging.debug("Executing natively in Linux...")

        try:
            import sys
            # Use subprocess.run for blocking operations
            # Reminder : os.getcwd() -> CWD = Current Working Directory
            # subprocess.run(full_command, check=True, cwd=os.getcwd(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            subprocess.run(
                full_command,
                check=True,
                cwd=self.current_directory,
                stdout=sys.stdout,
                stderr=sys.stderr,
                shell=True
            )
        except subprocess.CalledProcessError as e:
            # Capture error details if the command returns a non-zero exit code
            logging.error(f"{error_msg} FAILED (return code: {e.returncode}). Output:\n{e.output.decode()}")
            raise
        except FileNotFoundError:
            # Handle cases where 'wsl' or 'bash' or 'gcc' is not found
            logging.error(
                "ERROR: Command not found. Ensure the necessary executable (e.g., 'wsl', 'gcc', 'python3') is in the PATH.")
            raise


    # --- Core Workflow Commands ---

    def do_run_prj_scanning(self, line):
        """Executes the entire scanning suite"""
        logging.info("Starting the entire test suite scanning (requires WSL/Linux environment)...")

        try:
            result = subprocess.run(["python", "display_project.py"],
                                    capture_output=False,
                                    check=True)

            if result.returncode == 0:
                logging.info("\nProject scanning completed successfully!")
            else:
                # Should not be reached with check=True but kept for safety
                logging.error("\nScanning FAILED. Check the test output.")

        except subprocess.CalledProcessError as e:
            logging.error(
                f"\nExecution of display_project.py failed (return code: {e.returncode}). Check details above.")
        except FileNotFoundError:
            logging.error("\nERROR: Ensure 'python' is in the PATH.")

        # Clean up after tests
        self.do_cleanup(line)




    def do_manual(self, line):
        """Print all cmds help details"""
        self._manual(line=line)



    def do_compile(self, line):
        """Compiles the C program 'aoa_to_1d.c'."""
        try:
            compile_c_program()
            logging.info("Compilation of aoa_to_1d completed successfully.")
        except Exception as e:
            logging.error(f"Compilation error: {e}")

    def do_run_pipeline(self, line):
        """Executes the entire processing pipeline (aoa_to_1d -> median_filter.py) and generates output.csv."""
        logging.info("Starting the entire pipeline...")
        try:
            pipeline_called()
            logging.info(f"Pipeline completed. Results in {OUTPUT_CSV}.")
        except Exception as e:
            logging.error(f"Pipeline failed: {e}")

    # --- Maintenance Commands ---
    def do_cleanup(self, line):
        """Removes all temporary files (.csv, .fifo/.txt, aoa_to_1d executable)."""
        logging.info("Starting cleanup of temporary files...")

        # Remove files handled by pipeline.cleanup_files
        cleanup_files()

        # Remove the C executable
        exe_file = "aoa_to_1d"
        if os.path.exists(exe_file):
            os.remove(exe_file)
            logging.info(f"Removed executable: {exe_file}")

        # Remove INPUT_CSV
        #if os.path.exists(INPUT_CSV):
        #    os.remove(INPUT_CSV)
        #    logging.info(f"Removed input file: {INPUT_CSV}")

        logging.info("Cleanup completed.")

    # --- Test Commands ---
    def do_run_tests(self, line):
        """Executes the entire test suite defined in test_pipe.py."""
        logging.info("Starting the entire test suite (requires WSL/Linux environment)...")

        try:
            result = subprocess.run(["python3", "test_pipe.py"],
                                    capture_output=False,
                                    check=True)

            if result.returncode == 0:
                logging.info("\nALL TESTS PASSED successfully!")
            else:
                # Should not be reached with check=True but kept for safety
                logging.error("\nSOME TESTS FAILED. Check the test output.")

        except subprocess.CalledProcessError as e:
            logging.error(f"\nExecution of test_pipe.py failed (return code: {e.returncode}). Check details above.")
        except FileNotFoundError:
            logging.error("\nERROR: Ensure you are in a Linux/WSL environment and 'python3' is in the PATH.")

        # Clean up after tests
        self.do_cleanup(line)

    def do_run_make_automation(self, line):
        """
        Executes the make_automation.sh script:
        1. Compiles via Makefile.
        2. Runs test_pipe.py.
        3. Cleans temporary files.
        """
        logging.info("Executing make_automation.sh...")

        # We use the robust mechanism for running shell scripts
        try:
            self._execute_linux_command(shlex.split("bash make_automation.sh"), "make_automation.sh")
            logging.info("\nMAKE_AUTOMATION.SH COMPLETED SUCCESSFULLY (compilation, test, and cleanup).")
        except Exception:
            pass  # Error handled in _execute_linux_command


    # --- Stand-Alone Commands (New) ---

    def do_run_aoa_to_1d(self, line):
        """
        Executes the compiled C program aoa_to_1d, but only in a Linux operating system
        Usage: run_aoa_to_1d [H_ANCHOR]
        Uses: {self.PIPE_INPUT}, {self.PIPE_AOA}
        """
        h_anchor_val = line if line else h_anchor
        exe_file = "./aoa_to_1d"

        if not os.path.exists(exe_file):
            logging.error(f"Executable {exe_file} not found. Please run 'compile' first.")
            return

        logging.info(f"Executing {exe_file} with H_ANCHOR={h_anchor_val}")
        logging.info(f"Reading from {self.PIPE_INPUT} and writing to {self.PIPE_AOA}.")

        try:
            # Command: ./aoa_to_1d <input_pipe> <output_pipe> <h_anchor>
            subprocess.Popen([exe_file, self.PIPE_INPUT, self.PIPE_AOA, str(h_anchor_val)])
            logging.info(f"{exe_file} started in the background. It will wait for data in {self.PIPE_INPUT}.")
            # Note: This runs in the background. The user must feed data to PIPE_INPUT
            # and another process (like median_filter) must read from PIPE_AOA.
        except Exception as e:
            logging.error(f"Error running {exe_file}: {e}")

    def do_run_median_filter(self, line):
        """
        Executes median_filter.py.
        Usage: run_median_filter [TIME_WINDOW_MS]
        Uses: {self.PIPE_AOA}, {self.PIPE_FILTER}
        """
        time_window_val = line if line else time_window_ms
        logging.info(f"Executing median_filter.py with TIME_WINDOW={time_window_val} ms")
        logging.info(f"Reading from {self.PIPE_AOA} and writing to {self.PIPE_FILTER}.")

        try:
            # Command: python3 median_filter.py <input_pipe> <output_pipe> [time_window_ms]
            subprocess.Popen(["python3", "median_filter.py",
                              self.PIPE_AOA, self.PIPE_FILTER, str(time_window_val)])
            logging.info(f"median_filter.py started in the background. It will read from {self.PIPE_AOA}.")
        except Exception as e:
            logging.error(f"Error running median_filter.py: {e}")

    def do_run_test_pipe(self, line):
        """Executes test_pipe.py, the main test script."""
        logging.info("Starting test_pipe.py...")
        try:
            subprocess.run(["python3", "test_pipe.py"], capture_output=False, check=True)
            logging.info("\nTEST_PIPE.PY COMPLETED.")
        except subprocess.CalledProcessError as e:
            logging.error(f"\nTEST_PIPE.PY FAILED (return code: {e.returncode}).")
        except FileNotFoundError:
            logging.error("\nERROR: Ensure 'python3' is in the PATH.")

        self.do_cleanup(line)  # Clean up after running tests

    def do_run_all_sh_linux(self, line):
        """Executes the run_all.sh shell script but only in a Linux operating system"""
        logging.info("Executing run_all.sh...")
        try:
            # shlex.split is used to safely handle potential arguments, although run_all.sh is typically executed without them.
            command = shlex.split("./run_all.sh")
            subprocess.run(command, check=True, cwd=self.current_directory)
            logging.info("\nRUN_ALL.SH COMPLETED SUCCESSFULLY (compilation, test, and cleanup).")
        except subprocess.CalledProcessError as e:
            logging.error(f"\nRUN_ALL.SH FAILED (return code: {e.returncode}). Check script output for details.")
        except FileNotFoundError:
            logging.error(
                "\nERROR: Ensure 'run_all.sh' exists and has execution permissions (chmod +x run_all.sh).")

    def do_run_all_sh_windows(self, line):
        """Executes the run_all.sh shell script using the appropriate shell (Bash/WSL)."""
        logging.info("Executing run_all.sh...")

        # Determine the execution command based on the environment [Environment Dispatching]
        if os.name == 'nt' or 'WSL_DISTRO_NAME' not in os.environ:
            # We are likely in Windows/PyCharm, use 'wsl bash' to run the script inside WSL
            command = ["wsl", "bash", "run_all.sh"]
            logging.info("Attempting to execute via WSL...")
        else:
            # We are likely already inside a Linux/WSL terminal
            command = shlex.split("./run_all.sh")

        try:
            # Execute the command
            subprocess.run(command, check=True, cwd=self.current_directory)
            logging.info("\nRUN_ALL.SH COMPLETED SUCCESSFULLY (compilation, test, and cleanup).")
        except subprocess.CalledProcessError as e:
            logging.error(f"\nRUN_ALL.SH FAILED (return code: {e.returncode}). Check script output for details.")
        except FileNotFoundError:
            if os.name == 'nt':
                logging.error("\nERROR: Ensure WSL is installed and set up correctly.")
            else:
                logging.error(
                    "\nERROR: Ensure 'run_all.sh' exists and has execution permissions (chmod +x run_all.sh).")


    # --- Exit Commands ---
    def do_EOF(self, line):
        """Quit using CTRL+D (or CTRL+Z on Windows)
            Example:
        Welcome to ProjectCLI. Type "help" or "?" for available commands.
        BASH >> ^D
        Exiting ProjectCLI. Goodbye!

        Process finished with exit code 0
        """
        return self.do_quit(line=line)

    def do_quit(self, line):
        """Exit the CLI."""
        print("Exiting ProjectCLI. Goodbye!")
        return True

    do_exit = do_quit

    def postcmd(self, stop, line):
        print("The CLI has finished its task. ")
        return stop


if __name__ == '__main__':
    ProjectCLI().cmdloop(cli_hello_world)