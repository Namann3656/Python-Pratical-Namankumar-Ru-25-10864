# Name: Naman Kumar
# Roll Number: ERP-RU-25-10864
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re

sample_logs = [
    "2026-12-10 09:00:01 INFO Server started successfully",
    "2026-12-10 09:05:12 INFO User login successful",
    "2026-12-10 09:10:44 WARNING High memory usage detected",
    "2026-12-10 09:15:23 ERROR Database connection failed",
    "2026-12-10 09:16:00 INFO Retrying database connection",
    "2026-12-10 09:16:05 INFO Database connection restored",
    "2026-12-10 09:20:11 WARNING Disk space running low",
    "2026-12-10 09:25:30 ERROR Timeout while reading request",
    "2026-12-10 09:30:02 INFO Scheduled backup started",
    "2026-12-10 09:35:18 INFO Scheduled backup completed",
    "2026-12-10 09:40:00 INFO Cache cleared successfully",
    "2026-12-10 09:45:29 WARNING Slow response from API",
    "2026-12-10 09:50:10 ERROR Authentication token expired",
    "2026-12-10 09:55:41 INFO User logout completed",
    "2026-12-10 10:00:00 INFO Health check passed",
    "2026-12-10 10:05:12 WARNING CPU spike detected",
    "2026-12-10 10:10:19 INFO New worker thread spawned",
    "2026-12-10 10:15:33 ERROR Failed to send notification",
    "2026-12-10 10:20:45 INFO Configuration reloaded",
    "2026-12-10 10:25:59 INFO Server running normally",
]

with open("server.log", "w") as f:
    f.write("\n".join(sample_logs) + "\n")

with open("server.log", "r") as f:
    content = f.read()
    lines = content.splitlines()

words = re.findall(r'[A-Za-z]+', content.lower())
severity_counts = {
    "INFO": sum("INFO" in line for line in lines),
    "WARNING": sum("WARNING" in line for line in lines),
    "ERROR": sum("ERROR" in line for line in lines),
}
top_5 = Counter(words).most_common(5)

report = (
    f"--- Server Log Analysis Report ---\n"
    f"Total Lines: {len(lines)}\n"
    f"Total Words: {len(content.split())}\n"
    f"Total Characters: {len(content)}\n"
    f"Severity Counts: {severity_counts}\n"
    f"Top 5 Words: {top_5}\n"
)

with open("report.txt", "w") as f:
    f.write(report)

with open("audit.txt", "a") as f:
    f.write(f"Report generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

print(report)
print("Files generated: server.log, report.txt, audit.txt")
