def price_calculate (price , discount):
    discount_amount = price * discount / 100
    final_price = price - discount_amount
    return final_price

price = int (input("enter product price:"))
discount = int (input("enter discount persentage:"))
result = price_calculate(price,discount)
print ("final price:", result)