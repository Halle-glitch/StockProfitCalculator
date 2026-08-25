def invested_money():

    buying_price = int(input("Buy price:"))
    shares = int(input("Shares:"))

    invested = shares * buying_price
    return invested, shares
    
invested, shares = invested_money()


def calculate_profit(invested, shares):

    selling_price = int(input("Sell price:"))

    amount = selling_price * shares 
    profit = amount - invested

    if profit > 0:
        print("Profit")
    elif profit < 0:
        print("Loss")
    else:
        print("Break-even")

    return profit

profit = calculate_profit(invested , shares)

def return_percentage(profit, invested):
     
    return_percentage = 0
        
    if invested > 0:
        return_percentage = profit / invested * 100
    else:
        print("Error")

    return return_percentage

percentage = return_percentage(profit, invested)
    
print("Invested:", invested)
print("Profit:", profit)
print("Return %:", percentage)