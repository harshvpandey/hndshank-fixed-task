Analyze the server access log located at `/app/access.log` and summarize the traffic.

Generate a JSON summary report and save it to `/app/report.json`.

Success Criteria:
1. The output report is a valid JSON file saved at `/app/report.json`.
2. The JSON contains a key `total_requests` representing the total number of requests in the log.
3. The JSON contains a key `unique_ips` representing the number of unique client IP addresses.
4. The JSON contains a key `top_path` representing the most frequently requested path.
