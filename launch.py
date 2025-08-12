import subprocess
import os

# Path to your Streamlit app
script_path = r"C:\Users\dell\Desktop\model-rural\app.py"

if not os.path.exists(script_path):
    print(f"Error: {script_path} not found!")
else:
    # Run streamlit using Python -m (avoids PATH issues)
    subprocess.run(["python", "-m", "streamlit", "run", script_path])
