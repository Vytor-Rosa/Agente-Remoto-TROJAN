#cmd
import subprocess
from shared.protocol import send_message

def cmd(c, data):
    """
    Execute a command in the shell and return the output.
    """

    try:
        process = subprocess.run(
            data,
            shell=False,
            capture_output=True,
            text=True,
            timeout=10
        )

        send_message(c, {
            "type": "cmd_response",
            "output": process.stdout,
            "error": process.stderr,
            "returncode": process.returncode
        })

    except subprocess.TimeoutExpired:
        send_message(c, {
            "type": "cmd_response",
            "output": "",
            "error": "Tempo limite de execução excedido."
        })

    except OSError as error:
        send_message(c, {
            "type": "cmd_response",
            "output": "",
            "error": str(error)
        })