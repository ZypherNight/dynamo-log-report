You have an access.log file in the working directory. Parse this log and summarize the traffic.

You must output a JSON file exactly at the absolute path: /app/report.json

Your JSON report must meet the following success criteria:
1. The report must contain a key named "total_requests" with the exact integer count of all requests in the log.
2. The report must contain a key named "unique_ips" with the exact integer count of unique client IP addresses.
3. The report must contain a key named "top_path" with the string of the single most frequently requested path.