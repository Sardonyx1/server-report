
import json
import csv


# Function 1: Load servers
def load_servers(filename):
    try:
        with open(filename, "r") as file:
            servers = json.load(file)

        return servers

    except FileNotFoundError:
        print(f"Error: {filename} was not found.")
        return []


# Function 2: Count servers
def count_servers(servers):
    running = 0
    stopped = 0

    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")


# Main execution
servers = load_servers("servers.json")

count_servers(servers)

def find_missing_owner(servers):
    missing_owner = []

    for server in servers:
        if "owner" not in server["tags"]:
            missing_owner.append(server["name"])

    print("Missing owner tag: " + ", ".join(missing_owner))
servers = load_servers("servers.json")

count_servers(servers)
find_missing_owner(servers)

# Function 4: Find servers with high CPU usage
def find_high_cpu(servers):
    high_cpu = []

    for server in servers:
        if server["cpu"] >= 80:
            high_cpu.append(server)

    names = [server["name"] for server in high_cpu]

    print("High CPU (80%+): " + ", ".join(names))

    return high_cpu

# Function 5: Save high CPU servers to CSV
def save_report(high_cpu, filename):
    fieldnames = ["name", "env", "status", "cpu"]

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for server in high_cpu:
            row = {
                "name": server["name"],
                "env": server["env"],
                "status": server["status"],
                "cpu": server["cpu"]
            }

            writer.writerow(row)

    print(f"Report saved to {filename}")

# Main execution
# Main execution
def main():
    servers = load_servers("servers.json")

    if not servers:
        return

    count_servers(servers)
    find_missing_owner(servers)

    high_cpu = find_high_cpu(servers)

    save_report(high_cpu, "report.csv")


if __name__ == "__main__":
    main()
