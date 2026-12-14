print("Enter a number: ")
N=int(input())
totalSum=0
evenSum=0
productSum=0

if N < 1:
    print("Invalid number")
    end = " "

while N > 1:
    number=int(input())
    totalSum += number
    productSum = productSum * number
    if number%2==0:
        evenSum += number
    N = N-1

print("Total sum: " , totalSum)
print("The sum of even numbers is : " , evenSum)
print("The product of numbers is: " , productSum)
