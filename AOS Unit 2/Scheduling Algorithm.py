n = int(input("Enter number of processes: "))
bt = []
for i in range(n):
    bt.append(int(input(f"Enter burst time for P{i+1}: ")))
quantum = int(input("Enter time quantum: "))
rem = bt[:]
wt = [0] * n
time = 0
done = False
while not done:
    done = True
    for i in range(n):
       if rem[i] > 0:
          done = False
          if rem[i] > quantum:
             time += quantum
             rem[i] -= quantum
          else:
             time += rem[i]
             wt[i] = time - bt[i]
             rem[i] = 0
for i in range(n):
   tat = bt[i] + wt[i]
   print(f"P{i+1} WT={wt[i]} TAT={tat}")
