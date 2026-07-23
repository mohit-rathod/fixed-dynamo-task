Analyze the Apache-style access log at `/app/access.log` and write the result as JSON to `/app/report.json`.

1. `/app/report.json` must contain one valid JSON object with exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` must be an integer equal to the number of non-empty request records in `/app/access.log`.
3. `unique_ips` must be an integer equal to the number of distinct client IP addresses in `/app/access.log`.
4. `top_path` must be a string containing the request path that occurs most frequently in `/app/access.log`.
