
number = int(input("Enter a number: "))

if number < 0:
    number = -number

sum = 0

if number == 0:
        count = 1

while number > 0:
      number = number // 10
      sum = sum + 1

print("Total number of digits: ", sum)
    


