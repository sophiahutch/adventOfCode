# 3-5
# 8-12
# 10-13

# get range and do 5-3+1 = 3 to the counter
# keep array of ranges so that you can check start and end numbers 
# if start is greater than end, move on
# if end is less than start, move on
# if start is greater than start above but less than end above, do end above - start at (recursively)

ranges = []
count = 0

with open("Day4/test1.txt", "r") as file:
    for line in file:
        line = line.strip()
        start2, end2 = line.split("-")
        new_start = start2
        new_end = end2
        for start, end in ranges:
            if new_start > start and new_end > end:
                count = new_end - end
                

            if new_end < end:
                
                    
                new_start = start
                break
            
        start, end = line.split("-")
        ranges.append((int(start),int(end)+1))
        print(ranges) 
        

    print(count)