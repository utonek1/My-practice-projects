#

import yfinance as yf
import matplotlib.pyplot as plt

print(" ") # To create a space
stock = input("Enter the stock symbol using Caps Lock(e.g AAPL, NVDA, BA): ")
range = input("Enter the period: ")
print(" ") # To create a space

if range == "1 year":
    range = "1y"

elif range == "2 years":
    range = "2y"

elif range == "5 years":
    range = "5y"

else:
    print("Invalid range. Please enter '1 year', '2 years', or '5 years'.")
    print(" ") # To create a space

data = yf.download(str(stock), period=str((range)), interval="1d")

price = data['Close'].dropna().squeeze().dropna()

avg = round(price.mean(), 2)

print("Average price for the stock", stock, "over the period of", range, "is:", avg)

plt.plot(price)
plt.show()