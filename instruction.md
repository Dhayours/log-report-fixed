There is an access log at /app/access.log. Each non-empty line follows the
Apache-style combined log format, e.g.:

192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

Parse the log and write a summary report to /app/report.json as a single JSON
object with exactly these three keys:

- total_requests: the number of non-empty lines in the log.
- unique_ips: the number of distinct client IPs, where the IP is the first
  whitespace-separated token on each line.
- top_path: the single most-requested path, where the path is the second
  token inside the quoted request (e.g. "/index.html" from the example
  above). If two or more paths are tied for the most requests, report
  whichever of them appears first in the log.

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.