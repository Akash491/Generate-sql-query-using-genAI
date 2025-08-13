import subprocess

# Run a command and capture output
result = subprocess.run([''], capture_output=True, text=True)

# Print the result
print(result.stdout)
