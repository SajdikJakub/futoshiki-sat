# futoshiki-sat



- Precise mathematical description of Futoshiki (parameters, decision variables, constraints, etc.)


    - Parameters:

        - grid of size n
        - cells of the grid filled with numbers, 0 up to n for each cell number (0 means the cell is empty)
        - inequalities for cells that are right next to each other horizontally/vertically


    - Decision variables:

        - value of each cell in the grid, number from 1 to n


    - Constraints:

        - for every row, no number can appear more than once
        - for each column, the same thing
        - inequalities must hold, so for every inequality, lets call it a < b, value of cell a is smaller then the value of b
        - if cell in the input does not have value 0, we cant change it




- Description my CNF encoding and any alternatives


    - Variables:

        - we create one variable for every triplet of row, column, value, meaning 'this cell has this value'
        - for n * n grid, with value of each in range(1, n+1), we get n*n*n variables total
        - for each variable we pick number using formula 'row * n * n + column * n + value', where row and column are values from 0 to n-1, value is from 1 to n as described above. Hence no space between variables is wasted. 


    - Clauses:

        - #clause 1: every cell needs to have a value
        - #clause 2: every cell has at most one value
        - #clause 3: one number per row
        - #clause 4: one number per column
        - #clause 5: if the input table has a number at some position, that value is fixed
        - #clause 6: the inequalities msut hold

        - Most clauses come from 2, 3, 4, because they are 4 nested loops, so I guess around n^4


    - Alternatives:

        - at first I jsut wanted to glue together row, column, value to get the var number, butit would waste a lot of space and also padding with 0s would be a problem



- Documentation for the script (including a description of the input format, output format), including the current date and time as a comment at the bottom of the file

    - (Requirements: Python 3 and the Glucose 4.2 SAT solver obviously)


    - How to run: python3 futoshiki.py INPUT_FILE OUTPUT_FILE (optional: -v, -cnf)

        - INPUT_FILE is path for input file
        - OUTPUT_FILE is path to file where the CNF formula in DIMACS we generate is stored in 
        - -v will optionally print the output of Glucose, everything from it
        - -cnf will optionally print the CNF formula itself


    - Input:

        - Format:

            - first line is n, size of the grid
            - next n lines are rows of the grid, numbers from 0 to n, where 0 means empty cell, n values per row
            - every line after the grid is inequality between neighbouring cells, form 'row1 col1 < row2 col2' or 'row1 col1 > row2 col2' where row and column is counted starting from 1, not 0

        - Example input:
            ```
            4
            1 0 0 0
            0 0 0 0
            0 0 0 0
            0 0 0 0
            1 2 > 1 3
            2 1 < 2 2
            2 3 < 2 4
            1 4 > 2 4
            3 1 > 3 2
            3 3 > 3 4
            3 1 > 4 1
            3 2 > 4 2
            ```

    - Output:

        - Format:
            - first line returned is SATISFIABLE / UNSATISFIABLE, 
            - in SATISFIABLE case, we also return the solved grid, one row per line


        - Example output:

            ```
            SATISFIABLE
            1 3 2 4
            3 4 1 2
            4 2 3 1
            2 1 4 3
            ```


- Description of the included instances


    - Everything inside 'examples' folder

    - 'four_satisfiable.txt' - satisfiable, 4x4 grid, 1 given value, 8 inequalities, solvable by hand
    - 'three_unsatisfiable.txt' - unsatisfiable, 3x3 grid, 2 given values, 3 inequalities, can by proven by hand it is not solvable
    - '10_satisfiable' - satisfiable, 10 x 10 grid, no given values, no inequalities, used for experiments
    - '20_satisfiable' - satisfiable, 20 x 20 grid, no given values, no inequalities, used for experiments
    - '30_satisfiable' - satisfiable, 30 x 30 grid, no given values, no inequalities, used for experiments
    - '40_satisfiable' - satisfiable, 40 x 40 grid, no given values, no inequalities, used for experiments
    - '50_satisfiable' - satisfiable, 50 x 50 grid, no given values, no inequalities, used for experiments



- Description of the experiments I conducted (e.g., how large an instance can my script solve in a reasonable amount of time?), and the code for conducting these experiments


    - experiment inputs listed above, code for generating them is 'experiment.py', creates empty grids of sizes 10, 20, 30, 40, 50. Always satisfiable since no numbers nor inequalities given.
    
    - run it with 'python3 experiment.py'

    - Results:

        - n=10: 2.2094430923461914 solvable
        - n=20: 8.58646821975708 solvable
        - n=30: 28.973876237869263 solvable
        - n=40: 195.22553038597107 solvable
        - n=50: 349.99508714675903 solvable

    - Things I noticed:

        - time grows with size of the formula, which is around n*n*n*n clauses, not because of how hard the puzzle is. most time goes into the construction of the clauses
        - on the 30 to 40 jump the growth is bigger than expected, I think it's caused by my computer running out of memory so I had to close some applications
        - I am on windows, so using wsl was probably slower than actually running it on Linux
        - I did not try it on for example 50% fileld grids, did not build generator of random puzzles
        - 50 is around the limit of my computer


<!-- Last updated: 2026-11-30 12:51 -->