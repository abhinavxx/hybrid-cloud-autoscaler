Hybrid Cloud Auto-Scaler (GCP + Ubuntu)
#Project Overview
This project implements a Hybrid Cloud Bursting architecture. It features a local monitoring system (simulated on an Ubuntu VM) that detects high CPU utilization. When a specific threshold is met, the system automatically triggers the deployment of additional computing resources in Google Cloud Platform (GCP).

#Features
Real-time Monitoring: Continuously tracks local CPU percentage using psutil.

Automated Scaling: Automatically starts a GCP Compute Engine instance (cloud-server) when local load > 75%.

Secure Authentication: Uses Google Service Accounts and IAM roles for secure API communication.

#Tech Stack
Local OS: Ubuntu 24.04 (VirtualBox)

Cloud Provider: Google Cloud Platform (Compute Engine)

Language: Python 3.x

Tools: stress (for load simulation), google-cloud-compute SDK.

#File Structure
monitor.py: The main execution script containing the monitoring logic and API calls.

README.md: Project documentation.

#Setup & Installation
Clone the Repo:

git clone https://github.com/[YOUR_USERNAME]/[YOUR_REPO_NAME].git
Install Dependencies:

pip install -r requirements.txt
Configure Credentials:
Place your GCP service account JSON key in the root directory as credentials.json.

Set Environment Variable:

export GOOGLE_APPLICATION_CREDENTIALS="credentials.json"
How to Run
To simulate a high-load event and trigger the cloud scaling:

stress --cpu 4 --timeout 20 & python3 monitor.py
Troubleshooting Log (Key Learnings)
During development, several critical cloud engineering hurdles were cleared:

Authentication (401 Unauthorized): Fixed by synchronizing the Ubuntu system clock using ntpdate and refreshing exposed service account keys.

Resource Addressing (404 Not Found): Resolved by correctly mapping the script’s ZONE variable to us-central1-c.

Permissioning: Configured the Service Account with the Compute Instance Admin (v1) role to allow VM management.
