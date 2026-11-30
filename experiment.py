import os
import time

sizes = [10, 20, 30, 40, 50]
for size in sizes:
    file = f"examples/{size}_satisfiable"
    
    with open(file, 'w') as f:

        f.write(f"{size}\n")
        
        for i in range(size):
            
            row = [0]*size
            to_string = " ".join(map(str, row))
            f.write(f"{to_string}\n")

    start_time = time.time()

    
    os.popen(f"python3 futoshiki.py {file} formula.cnf").read()
    end_time = time.time() - start_time
    out = os.popen(f"python3 futoshiki.py {file} formula.cnf").read()
    status = out.split("\n")[0]
    print(f"n={size}: {end_time} s, {status}")