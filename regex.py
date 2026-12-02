import re
text= "Order #4521 shipped, Order #78 pending, Order #903 done"
orders=re.findall(r"Order #\d+",text)
print(orders)
