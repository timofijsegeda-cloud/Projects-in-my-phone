import subprocess

subprocess.run(['pkg', 'update', '&&', 'pkg', 'upgrade', '-y'])
