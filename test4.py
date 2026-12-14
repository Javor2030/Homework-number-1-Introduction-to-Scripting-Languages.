grades_sum = 0
valid_count = 0
excellent_count = 0
first_input = True

while True:
    grade = int(input())

    if grade == 0:
        if first_input:
            print("No grades")
        break

    first_input = False

    if grade < 2 or grade > 6:
        print("Invalid grade")
        continue

    grades_sum += grade
    valid_count += 1

    if grade == 6:
        excellent_count += 1

if valid_count > 0:
    average = grades_sum / valid_count
    print(f"Average: {average:.2f}" )
    print("Number of perfect grades (6): " , excellent_count)
elif not first_input:
    print("There are not any valid grades")