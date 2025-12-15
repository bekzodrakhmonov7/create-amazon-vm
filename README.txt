Prerequisites
1) AWS account
2) IAM user credentials configured locally (Access key + Secret key)
3) Python 3.10+ installed
4) AWS CLI installed (recommended)

Setup (Windows PowerShell example)
1) Configure AWS credentials:
   aws configure

2) Create and activate a virtual environment:
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

3) Install dependencies:
   pip install -r requirements.txt

Run
1) Execute:
   python create_vm_minimal.py

2) When prompted:
   - Enter AWS region (example: eu-central-1).

Output
- The script prints:
  - Instance ID
  - Public IP
  - Public DNS






