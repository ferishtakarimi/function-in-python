def ananlyze_sales (daily_salse):
    total = sum (daily_salse)
    average = total/len(daily_salse)
    maximum = max(daily_salse)
    minimum = min(daily_salse)
    result = {
        "total sales": total,
        "average salse": average,
        "maximum sales": maximum,
        "minimum sales": minimum
    }
    return result
daily_sales = list (map(int, input("enter daily sales:").split()))
print(ananlyze_sales(daily_sales))