# Weekly Shopkeeper: Profit or Loss and Percentage
# A shopkeeper runs a small business for a week. Every day, the shopkeeper buys a certain number of units of a product and sells a certain number of units of that product, repeating the same routine each day for 7 days. At the end of the week, the shopkeeper wants to know whether there was a profit or a loss, the amount, and the corresponding percentage.
# Write a Python program that takes the required details and determines whether the shopkeeper made a profit or a loss over the week, along with the amount and percentage.

cp = []
sp = []
for i in range(1,8):
    n1 = int(input(f"Enter the cost price of units of a product in day {i} : "))
    n2 = int(input(f"Enter the selling price of units of a product in day {i} : "))
    cp.append(n1)
    sp.append(n2)

cp = sum(cp)
sp = sum(sp)

if sp>cp:
    profit = ((sp - cp) / cp)*100
    print("Total Profit percentage after a week is",profit,"%")
else:
    loss = ((cp - sp) / cp)*100
    print("Total Loss percentage after a week is",loss,"%")
