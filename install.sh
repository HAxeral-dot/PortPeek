#!/usr/bin/env bash
# PortPeek installation commands (Linux / macOS)
# Usage: bash install.sh
set -e

# 1. Check Python version (3.9+ required)
python3 --version

# 2. (Debian/Ubuntu only) install Python and venv support if missing
#    sudo apt update && sudo apt install -y python3 python3-venv git

# 3. (macOS only) install Python with Homebrew if missing
#    brew install python git

# 4. Get the code (replace with your repository URL)
#    git clone https://github.com/<your-username>/portpeek.git
#    cd portpeek

# 5. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# 6. Install dependencies (none required, but keeps the workflow standard)
pip install --upgrade pip
pip install -r requirements.txt

# 7. Make the script executable and test it
chmod +x port_scanner.py
python port_scanner.py 127.0.0.1 -p 1-1024

echo "PortPeek is ready. Activate later with: source venv/bin/activate"
