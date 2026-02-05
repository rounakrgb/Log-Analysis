# log_analyzer.py

# -----------------------------
# Reading logs from file
# -----------------------------
def read_logs_from_file(filename):
    logs = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            # skip empty lines
            if not line:
                continue

            parts = line.split()

            # make sure line has enough data
            if len(parts) < 5:
                continue   # skip bad lines safely

            try:
                log = {
                    "ip": parts[0],
                    "date": parts[1],
                    "time": parts[2],
                    "url": parts[3],
                    "status": int(parts[4])
                }
                logs.append(log)

            except ValueError:
                # if status is not a number
                continue

    return logs


# -----------------------------
# Total logs processed
# -----------------------------
def total_logs(logs):
    return len(logs)


# -----------------------------
# Occurrence of each status code
# -----------------------------
def log_occurrence(logs):
    status_log = {}

    for log in logs:
        status = log["status"]
        status_log[status] = status_log.get(status, 0) + 1

    return status_log


# -----------------------------
# Categorize logs by level
# -----------------------------
def filtering_logs(status_log):
    status_code = {"Info": 0, "Error": 0, "Warning": 0}

    for code, count in status_log.items():
        if 200 <= code <= 399:
            status_code["Info"] += count
        elif 400 <= code <= 499:
            status_code["Error"] += count
        elif 500 <= code <= 599:
            status_code["Warning"] += count

    return status_code


# -----------------------------
# Most frequent user (IP)
# -----------------------------
def frequent_user(logs):
    user_count = {}

    for log in logs:
        ip = log["ip"]
        user_count[ip] = user_count.get(ip, 0) + 1

    return user_count


def most_frequent_user(user_count):
    return max(user_count, key=user_count.get)


# -----------------------------
# MAIN EXECUTION
# -----------------------------

if __name__ == "__main__":
    logs = read_logs_from_file("my_syslog.txt")

    total = total_logs(logs)
    status_log = log_occurrence(logs)
    status_code = filtering_logs(status_log)
    users = frequent_user(logs)
    top_user = most_frequent_user(users)

    print("Total logs:", total)
    print("Status occurrence:", status_log)
    print("Log level summary:", status_code)
    print("Most active user:", top_user)
