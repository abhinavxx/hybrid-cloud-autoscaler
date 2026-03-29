import psutil
import time
import os
from google.cloud import compute_v1

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials.json"

PROJECT = "hybrid-cloud-assignment"
ZONE = "us-central1-c"
VM_NAME = "cloud-server"

def start_gcp_instance():
    print("\n[!] CPU > 75% detected! Starting Google Cloud VM..")
    client = compute_v1.InstancesClient()
    try:
        client.start(project=PROJECT, zone=ZONE, instance= VM_NAME)
        print(f"Sucess: {VM_NAME} is now booting in the cloud.")
    except Exception as e:
        print(f"Error: {e}")

print("Monitoring local CPU..")
while True:
     cpu = psutil.cpu_percent(interval=1)
     print(f"Current Usage:{cpu}%",end="\r")

     if cpu>75:
           start_gcp_instance()
           break
     time.sleep(1)
