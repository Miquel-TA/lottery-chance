Lottery Draw Simulator

This program simulates a lottery-style draw without number repetition.

You choose a maximum number. You choose a target number within that range. The program shuffles all numbers from 1 to the maximum and starts drawing unique numbers until it lands on the target. It writes how many draws it took into a text file called lottery_tries.txt. It also writes all drawn numbers in order.

How to run:

1. Install Python 3.
2. Save the script as lottery_sim.py.
3. Run: python lottery_sim.py
4. Enter the maximum number when asked.
5. Enter your target number when asked.
6. The result is printed and also saved to lottery_tries.txt.

Expected behavior:
The target’s position is equally likely to appear anywhere in the shuffled list. On average, it will be found around the halfway point.

Notes:
The program stores all numbers in memory. Very large maximum values will use more memory.
Remove writing the full sequence if a smaller output file is desired.
