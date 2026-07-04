import subprocess
import os

PORT = os.environ.get("PORT", "8080")

print("Running evaluation suite...")

subprocess.run([
    "agenteval",
    "run",
    "--suite",
    "demo/math_agent_suite.yaml"
])

print("Starting dashboard...")

subprocess.run([
    "agenteval",
    "dashboard",
    "--port",
    PORT
])
