def read_instance(path):
    with open(path) as f:
        lines = []
        for line in f:
            lines.append(line)
    n = int(lines[0])
    grid = []
    for i in range(1, n+1):
        line = lines[i].strip()
        grid.append([int(x) for x in line.split()])
    inequalities = []
    for i in range(n+1, len(lines)):
        line = lines[i].strip().split()
        nums1 = (int(line[0])-1, int(line[1])-1)
        nums2 = (int(line[3])-1, int(line[4])-1)
        if line[2] == '<':
            inequalities.append((nums1, nums2))
        else:
            inequalities.append((nums2, nums1))

    return n, grid, inequalities
