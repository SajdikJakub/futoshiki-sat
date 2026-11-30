import os
import time

# we generates empty n*n grids that are solvable and measure
# how long futoshiki.py takes to solve each of the sizes.
# Note: n=40, n=50 needs a lot of ram, my comp crashed a bit (need a new one for christmas).


sizes = [10, 20, 30, 40, 50]
for size in sizes:   #create size * size empty grids, surely solvable
    file = f"examples/{size}_satisfiable"
    
    with open(file, 'w') as f:

        f.write(f"{size}\n")
        
        for i in range(size):  
            
            row = [0]*size
            to_string = " ".join(map(str, row))
            f.write(f"{to_string}\n")

    start_time = time.time()

    
    out = os.popen(f"python3 futoshiki.py {file} formula.cnf").read()
    end_time = time.time() - start_time
    status = out.split("\n")[0]
    print(f"n={size}: {end_time} s, {status}")    #for each size*size grid, we return size, duration, s/n