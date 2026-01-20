ranges = []
nums = []
range_section = True
count = 0

with open("Day4/test2.txt", "r") as file:
    for line in file:
        line = line.strip()

        if line == "":
            range_section = False
            continue
            
        if range_section:
            start, end = line.split("-")
            ranges.append((int(start),int(end)+1))
        else:
            nums.append(int(line))
    for num in nums:
        for start, end in ranges:
            if start <= num <= end:
                count += 1
                break

    print(count)

        