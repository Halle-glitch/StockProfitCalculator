def invested_money():

    buying_price = float(input("Buy price:"))
    shares = float(input("Shares:"))
    

    invested = shares * buying_price
    return invested, shares
    
invested, shares = invested_money()

selling_price = float(input("Selling price:"))

def calculate_profit(invested, shares, selling_price):

    amount = selling_price * shares 
    profit = amount - invested

    if profit > 0:
        result = "Profit"
    elif profit < 0:
        result = "Loss"
    else:
        result = "Break even"

    return profit, result

profit, result = calculate_profit(invested , shares, selling_price)

def return_percentage(profit, invested):
     
    return_percentage = 0
        
    if invested > 0:
        return_percentage = profit / invested * 100
    else:
        print("Error")

    return return_percentage

percentage = return_percentage(profit, invested)
    
print("Result:", result)
print("Invested:", round(invested,2))
print("Profit:", round(profit,2))
print("Return %:", round(percentage,2))