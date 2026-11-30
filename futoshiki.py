import sys
import os
# example input:

# 3
# 0 0 1
# 0 0 0
# 2 0 0
# 1 1 < 1 2
# 3 3 > 2 3
# 3 1 > 3 2

def read_instance(path):
    with open(path) as f:
        lines = []
        for line in f:
            lines.append(line)


    n = int(lines[0]) # first line of input is size of the grid
    grid = []


    for i in range(1, n+1):     #lines containing grid
        line = lines[i].strip()
        grid.append([int(x) for x in line.split()]) #split each line and turn it into list of ints
    
    
    inequalities = []
    for i in range(n+1, len(lines)):  #everything after the grid in input are inequalities
        line = lines[i].strip().split()
        nums1 = (int(line[0])-1, int(line[1])-1)
        nums2 = (int(line[3])-1, int(line[4])-1)
        
        if line[2] == '<':     #inequalities stored as tuples, smaller on left
            inequalities.append((nums1, nums2))
        else:
            inequalities.append((nums2, nums1))

    return n, grid, inequalities

def variable(n, x, y, val):
    # at first I wanted to glue them together or multiply by 100 and 10,
    # but neither would work for bigger n and wastes space, hence I came up with multiplything
    # by the size of the grid, that way we do not waste any space between variables,
    # and no matter how big the n is, each variable will stay uniqe
    return x*n*n + y*n + val


def encoding(n, grid, inequalities):
    clauses = []
    #clause 1: every cell needs to have a value
    for i in range(n):
        for j in range(n):
            single_claude = []
            for val in range(1, n+1):
                var = variable(n, i, j, val)
                single_claude.append(var)
            clauses.append(single_claude)

    #clause 2: every cell has at most one value
    for i in range(n):
        for j in range(n):
            for val1 in range(1, n):
                for val2 in range(val1+1, n+1): #using this double loop we create every unique combo

                    var1 = variable(n, i, j, val1)
                    var2 = variable(n, i, j, val2)
                    clauses.append([-var1, -var2]) # not(a and b) = (not a) OR (not b)

    #clause 3: one number per row
    for row in range(n):
        for val in range(1, n+1):
            for pos1 in range(n-1):
                for pos2 in range(pos1+1, n):
                    var1 = variable(n, row, pos1, val)
                    var2 = variable(n, row, pos2, val)
                    clauses.append([-var1, -var2])

    #clause 4: one number per column
    for col in range(n):
        for val in range(1, n+1):
            for pos1 in range(n-1):
                for pos2 in range(pos1+1, n):
                    var1 = variable(n, pos1, col, val)
                    var2 = variable(n, pos2, col, val)
                    clauses.append([-var1, -var2])

    # clause 4: if the input table has a number at some position, that value is fixed
    for row in range(n):
        for col in range(n):
            if grid[row][col] != 0:
                var = variable(n, row, col, grid[row][col])
                clauses.append([var])

    # last clause hopefully, the inequalities msut hold:
    for inequality in inequalities:
        smallx, smally = inequality[0]
        bigx, bigy = inequality[1]
        for val_small in range(1, n):
            for val_big in range(val_small+1, n+1):
                var1 = variable(n, smallx, smally, val_big)
                var2 = variable(n, bigx, bigy, val_small)
                clauses.append([-var1, -var2])
    return clauses


def dimacs_file(n, clauses, output_file):
    n_of_vars = n*n*n
    n_of_clauses = len(clauses)
    with open(output_file, "w") as f:
        f.write(f"p cnf {n_of_vars} {n_of_clauses}\n")
        for clause in clauses:
            to_string = [str(num) for num in clause]
            line = " ".join(to_string)
            f.write(f"{line} 0\n")

def glucose(cnf):
    out = os.popen(f"./glucose -model {cnf}").read()
    variables = set()
    for line in out.split('\n'):
        if line == "":
            continue

        if line[0] == 's':
            trash, status = line.split()
        elif line[0] == 'v':
            vars = line.split()
            for i in range(1, len(vars)):
                if int(vars[i]) > 0:
                    variables.add(int(vars[i]))
    return status, variables, out

def create_solution(n, variables):
    grid = []
    for i in range(n):
        grid.append([0]*n)
    for i in range(n):
        for j in range(n):
            for var in range(1, n+1):
                if variable(n, i, j, var) in variables:
                    grid[i][j] = var
    return grid


#set all the required variables
n, grid, inequalities = read_instance(sys.argv[1])
clauses = encoding(n, grid, inequalities)
dimacs_file(n, clauses, sys.argv[2])
status, variables, out = glucose(sys.argv[2])


print(status)

# print glucose whole output if -v flag included
if "-v" in sys.argv:
    print(out)

# print generated CNF formula if -cnf flag included in the command
if "-cnf" in sys.argv:
    with open(sys.argv[2]) as f:
        print(f.read())


if status == "SATISFIABLE":
    for row in create_solution(n, variables):
        print(" ".join(map(str, row)))