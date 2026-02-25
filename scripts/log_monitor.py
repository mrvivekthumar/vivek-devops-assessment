import logging
import random
import time
import sys
import os
import subprocess

if len(sys.argv) < 2:
    print("ERROR: Please provide a log file path.")
    print("Example: python3 log_monitor.py ~/devops-assessment/logs/app.log")
    sys.exit(1)

log_path = sys.argv[1]
report_path = os.path.expanduser("~/devops-assessment/logs/report.txt")


logging.basicConfig(
    filename=log_path,
    filemode='a', 
    format='%(asctime)s | %(levelname)8s | %(message)s',
    level=logging.INFO
)

log_list = [
    "Database connection timeout",
    "Request received from 192.168.1.1",
    "Database connection timeout",
    "Request received from 192.168.1.1",
    "Invalid API key provided",
    "Request received from 172.16.254.1",
    "Database connection timeout",
    "Request received from 192.168.1.1",
    "Database connection timeout",
    "Request received from 192.168.1.1",
    "Memory limit exceeded",
    "Request received from 10.0.0.5",
    "Database connection timeout",
    "Request received from 192.168.1.1",
    "Database connection timeout",
    "Request received from 192.168.1.1",
    "Connection reset by peer",
    "Request received from 192.168.1.42",
    "Database connection timeout",
    "Request received from 192.168.1.1",
    "Database connection timeout",
    "Request received from 192.168.1.1",
    "Gateway Timeout (504)",
    "Request received from 10.0.0.101",
    "Database connection timeout",
    "Request received from 192.168.1.1",
    "Database connection timeout",
    "Request received from 192.168.1.1",
    "Permission denied: Access level 2"
]


log_tuple = ("INFO", "WARNING" , "ERROR")


def generate_fake_logs(count):

    logger = logging.getLogger("FakeLogging")
    
    for i in range(count):
        level = random.choice(log_tuple)
        message = random.choice(log_list)
        
        # Log the message based on the chosen level
        if level == "INFO":
            logger.info(f"{message}")
        elif level == "WARNING":
            logger.warning(f"{message}")
        elif level == "ERROR":
            logger.error(f"{message}")
            
        time.sleep(0.1)


generate_fake_logs(50)

log_report = {}
uniquue_message = set()
total_lines = 0

log_report["INFO"] = 0
log_report["WARNING"] = 0
log_report["ERROR"] = 0

with open(log_path, 'r') as f:
    
    for line in f:
        parts = line.split('|')

        level = parts[1].strip()
        message = parts[2].strip()

        log_report[level] += 1

        uniquue_message.add(message)

        total_lines += 1

with open(report_path,'w+') as f:
    f.write("\n===== Log Report =====\n\n")
    f.write(f"{'Total Lines':<17}:{total_lines}\n\n")
    
    for level , value in log_report.items():
        f.write(f"{level:<17}:{value}\n\n")

    f.write(f"{'Unique Errors':<17}\n\n")
    
    for msg in uniquue_message:
        f.write(f"- {msg}\n\n")

result = subprocess.run(["systemctl","is-active" , "nginx.service"],capture_output=True, check=False, text=True)
status = result.stdout.strip()
with open(report_path,'a') as f:
    if status=="active":
        f.write(f"{'Nginx Status':<17} : Running")
    else:
        f.write(f"{'Nginx Status':<17} : Stopped")
        print(f"[WARNING] Nginx is not running! Please investigate.")
