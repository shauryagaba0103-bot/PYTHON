def total_calc(billamount,gstpercentage):
    return billamount + (gstpercentage/100)*billamount
a = float(input("ENTER THE BILL AMOUNT"))
b = float(input("ENTER THE GST PERCENTAGE"))
print("₹",total_calc(a,b),"is the cost to pay")