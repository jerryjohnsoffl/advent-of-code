from collections import Counter

with open("input.txt", "r", encoding="utf-8") as file:
    numbers = file.read().splitlines()

count = Counter(numbers)
most_common = count.most_common(3)

#part 1
def most_common_numbers():
    most_common = count.most_common(3)
    num_list = []
    result = 1

    #display most occuring numbers
    for i in range(len(most_common)):
        print(f"Most common number {i+1}:", most_common[i][0], "Count:", most_common[i][1])

    #add them to number list
    for i in range(len(most_common)):
        num = int(most_common[i][0])
        num_list.append(num)

    #multiply the numbers
    for i in range(len(num_list)):
        result *= num_list[i]

    print("Product of most occuring 3 numbers: ",result)

#part 2
def least_common_numbers():
    least_common = count.most_common()[-3:]
    num_list = []
    result = 1

    for i in range(len(least_common)):
        print(f"Least common number {i+1}:", least_common[i][0], "Count:", least_common[i][1])
    
    for i in range(len(least_common)):
        num = int(least_common[i][0])
        num_list.append(num)

    for i in range(len(num_list)):
        result *= num_list[i]
    
    print("Product of least occuring 3 numbers: ",result)

most_common_numbers()
least_common_numbers()