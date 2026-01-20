# 987654321111111 --> 98
# 811111111111119 --> 89
# 234234234234278 --> 78

# hold the biggest number and then the second largest after that number, 
# if the second one is bigger than the first one, change the first to the second unless it is the last number

with open("Day3/test2.txt", "r") as file:
    lines = file.readlines()
    count = 0
    for line in lines:
        first_num = line[0]
        second_num = line[1]
        length_num = len(line)
        for i in range(length_num-2):
            if (first_num<line[i]):
                first_num=second_num
                second_num=line[i+1]
            elif (line[i+1]>second_num):
                second_num = line[i+1]
        count += int(first_num)*10 + int(second_num)
        
    print(count)


            
        # while (first_num>second_num):
        #     # keep first_num

        