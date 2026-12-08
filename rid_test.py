import subprocess


def get_python_version():
    return subprocess.run(
        ["python", "--version"],
        shell=False,
        capture_output=True,
        text=True
    )
