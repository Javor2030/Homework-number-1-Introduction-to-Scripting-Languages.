print("Enter a number")
N=int(input())
temp=N
positiveCount=0
negativeCount=0
zerosCount=0

if N <= 0 :
    print("Invalid number")
    end = " "


while temp > 0:
    number = int(input())
    if number > 0:
        positiveCount += 1
    elif number < 0:
        negativeCount += 1
    else:
        zerosCount += 1    
    temp = temp - 1

print("Negative numbers: " , negativeCount)
print("Positive numbers: " , positiveCount)
print("Zeros: " , zerosCount)