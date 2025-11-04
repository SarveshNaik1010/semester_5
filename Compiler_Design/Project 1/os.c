#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int pid;
    int arrivalTime;
    int burstTime;
    int remainingTime;
    int startTime;
    int completionTime;
    int waitingTime;
    int turnaroundTime;
} Process;

void calculateTimes(Process p[], int n) {
    int time = 0, completed = 0, minIndex;
    int minRemaining;
    int isIdle = 0;

    while (completed < n) {
        minRemaining = 100000;  // large number
        minIndex = -1;

        // Find process with minimum remaining time at current time
        for (int i = 0; i < n; i++) {
            if (p[i].arrivalTime <= time && p[i].remainingTime > 0) {
                if (p[i].remainingTime < minRemaining) {
                    minRemaining = p[i].remainingTime;
                    minIndex = i;
                }
            }
        }

        if (minIndex == -1) { // CPU idle (no process arrived)
            time++;
            isIdle = 1;
            continue;
        }

        // If process starts first time
        if (p[minIndex].remainingTime == p[minIndex].burstTime) {
            p[minIndex].startTime = time;
        }

        // Execute process for 1 unit of time
        p[minIndex].remainingTime--;
        time++;

        // If process finished
        if (p[minIndex].remainingTime == 0) {
            p[minIndex].completionTime = time;
            p[minIndex].turnaroundTime = p[minIndex].completionTime - p[minIndex].arrivalTime;
            p[minIndex].waitingTime = p[minIndex].turnaroundTime - p[minIndex].burstTime;
            completed++;
        }
    }
}

int main() {
    int n;
    printf("Enter number of processes: ");
    scanf("%d", &n);

    Process p[n];

    for (int i = 0; i < n; i++) {
        p[i].pid = i + 1;
        printf("Enter arrival time and burst time for process P%d: ", i + 1);
        scanf("%d %d", &p[i].arrivalTime, &p[i].burstTime);
        p[i].remainingTime = p[i].burstTime;
    }

    calculateTimes(p, n);

    printf("\nPID\tArrival\tBurst\tStart\tCompletion\tWaiting\tTurnaround\n");
    for (int i = 0; i < n; i++) {
        printf("P%d\t%d\t%d\t%d\t%d\t\t%d\t%d\n", 
               p[i].pid, p[i].arrivalTime, p[i].burstTime, p[i].startTime,
               p[i].completionTime, p[i].waitingTime, p[i].turnaroundTime);
    }

    // Calculate average times
    float avgWT = 0, avgTAT = 0;
    for (int i = 0; i < n; i++) {
        avgWT += p[i].waitingTime;
        avgTAT += p[i].turnaroundTime;
    }
    avgWT /= n;
    avgTAT /= n;

    printf("\nAverage Waiting Time: %.2f", avgWT);
    printf("\nAverage Turnaround Time: %.2f\n", avgTAT);

    return 0;
}
