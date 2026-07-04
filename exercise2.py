#program which repeatedly reads integers until the user 
# enters “done”. Once “done” is entered, print out the 
# total, count, and average of the integers.

largest = None
smallest = None
while True:
    num = input("Enter a number: ")
    if num == "done":
        break
    try:
        num = int(num)
    except:
        print('Invalid input')
        continue
    print(num)
    if largest is None or num>largest:
        largest = num
    if smallest is None or num<smallest:
        smallest = num
print("Maximum is", largest)
print("Minimum is", smallest)
