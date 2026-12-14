print("Enter a number")
k = int(input())

if k < 1 or k > 10:
    print("Invalid number")
else:
    even_count = 0
    total_sum = 0

    for i in range(1, 11):
        result = k * i
        print(" k x i = " , result)
        if result % 2 == 0:
            even_count += 1
        total_sum += result

    print("The number of even sum: " , even_count)
    print("Total sum: " , total_sum)