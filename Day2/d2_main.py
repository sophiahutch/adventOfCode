## add up all duplicates
## 11-22 --> 11, 22
## 95-115 --> 99
## 998-1012 --> 1010

with open("test2.txt", "r") as file:
    contents = file.read()
    sections = contents.split(",")
    final_sum=0

    for sec in sections:
        start, end = sec.split("-")
        start = int(start)
        end = int(end)
        diff = end-start
        while diff>-1:
            mid = len(str(start)) // 2
            left = str(start)[:mid]
            right = str(start)[mid:]
            if left == right:
                final_sum +=start
                print(start)
            start +=1
            diff-=1
    print(final_sum)

         