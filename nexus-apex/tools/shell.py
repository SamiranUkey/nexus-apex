import subprocess
import os
from typing import Tuple

class ShellExecutor:
    """
    The 'Hands' of Nexus Apex.
    Executes shell commands in a controlled manner and returns the output.
    """
    def __init__(self, allowed_dirs=None):
        # Default to the nexus-apex workspace for safety
        self.allowed_dirs = allowed_dirs or [os.getcwd()]

    def execute(self, command: str) -> Tuple[int, str, str]:
        """
        Executes a bash command.
        Returns: (return_code, stdout, stderr)
        """
        try:
            # We use shell=True to allow pipes and redirects, but in a production 
            # environment, we would use a more restricted execution shell.
            process = subprocess.Popen(
                command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                cwd=os.getcwd()
            )
            stdout, stderr = process.communicate(timeout=300) # 5 minute timeout
            return process.returncode, stdout, stderr
        except subprocess.TimeoutExpired:
            process.kill()
            return -1, "", "Error: Command timed out after 300 seconds."
        except Exception as e:
            return -1, "", f"Unexpected Execution Error: {str(e)}"

if __name__ == "__main__":
    shell = ShellExecutor()
    code, out, err = shell.execute("ls -la")
    print(f"Code: {code}\nOut: {out}\nErr: {err}")
