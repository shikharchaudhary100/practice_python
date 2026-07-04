#Rewrite your pay computation to give the employees 1.5
#times the hourly rate for hours worked above 40 hours

def calculatepay(h, r):
    if h <= 40:
        pay = h*r
    else:
        pay = 40*r+(h-40)*r*1.5
    return pay
hrs = input("enter the hours: ")
try:
    h = float(hrs)
except:
    print("invalid hours")

rte = input("enter the rate: ")
try:
    r = float(rte)
except:
    print("invalid rate")
p = calculatepay(h,r)
print("hours:",h,"rate:",r,"pay:",p)