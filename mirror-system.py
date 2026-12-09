import subprocess

check = subprocess.run(['checkupdates'], capture_output=True, text=True)
