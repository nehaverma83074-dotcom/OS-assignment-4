class Process:
    def __init__(self, pid, at, bt):
        self.pid = pid
        self.at = at
        self.bt = bt
        self.rt = bt   # Remaining Time
        self.ct = 0
        self.tat = 0
        self.wt = 0


def round_robin(processes, tq):
    time = 0
    queue = []
    completed = []
    
    processes.sort(key=lambda x: x.at)
    i = 0   # pointer for processes

    while queue or i < len(processes):
        
        # Add arrived processes to queue
        while i < len(processes) and processes[i].at <= time:
            queue.append(processes[i])
            i += 1

        if queue:
            p = queue.pop(0)

            if p.rt > tq:
                time += tq
                p.rt -= tq
            else:
                time += p.rt
                p.rt = 0
                p.ct = time
                p.tat = p.ct - p.at
                p.wt = p.tat - p.bt
                completed.append(p)

            # Add newly arrived processes during execution
            while i < len(processes) and processes[i].at <= time:
                queue.append(processes[i])
                i += 1

            # If process not finished, push back to queue
            if p.rt > 0:
                queue.append(p)

        else:
            time += 1   # CPU idle

    # Display result
    print("\n--- Round Robin ---")
    print("PID\tAT\tBT\tCT\tTAT\tWT")
    for p in completed:
        print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.ct}\t{p.tat}\t{p.wt}")


def calculate_avg(processes):
    n = len(processes)
    avg_wt = sum(p.wt for p in processes) / n
    avg_tat = sum(p.tat for p in processes) / n

    print("\nAverage Waiting Time:", avg_wt)
    print("Average Turnaround Time:", avg_tat)


# 🔹 Input
n = int(input("Enter number of processes: "))
processes = []

for i in range(n):
    pid = f"P{i+1}"
    at = int(input(f"Enter Arrival Time for {pid}: "))
    bt = int(input(f"Enter Burst Time for {pid}: "))
    processes.append(Process(pid, at, bt))

tq = int(input("Enter Time Quantum: "))

# Run RR
round_robin(processes, tq)
calculate_avg(processes) 