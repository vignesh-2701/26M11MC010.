import re
ip_pattern=re.compile(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")
log_lines=["request from 123.167.12.1", "blocked 10.2.3.16", "ok 12.0.3.123" "21.2.3. "]
for line in log_lines:
    match= ip_pattern.search(line)
    if match:
        print(match.group())
