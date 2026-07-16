import math
import yfinance as yf
import matplotlib.pyplot as plt

# 1. Setup Parameters
spot = yf.Ticker("^NSEI").history(period="1d")["Close"].iloc[-1]
strike, T, r, sigma, steps = 25000, 30/365, 0.06, 0.20, 50
dt = T / steps
u = math.exp(sigma * math.sqrt(dt))
d = 1 / u
p = (math.exp(r * dt) - d) / (u - d)

# 2. Calculate terminal stock prices
terminal_prices = [spot * (u ** (steps - i)) * (d ** i) for i in range(steps + 1)]

# 3. Work backwards to find the option price
option_values = [max(price - strike, 0) for price in terminal_prices]
for step in range(steps, 0, -1):
    new_values = []
    for i in range(step):
        val = (p * option_values[i] + (1 - p) * option_values[i + 1]) * math.exp(-r * dt)
        new_values.append(val)
    option_values = new_values

print(f"NIFTY Spot: {spot:.2f}")
print(f"Option Price: {option_values[0]:.2f}")

# 4. Visualisation for your Project
plt.plot(terminal_prices, [max(p - strike, 0) for p in terminal_prices], 'r--')
plt.title("Option Payoff at Expiry")
plt.xlabel("Stock Price")
plt.ylabel("Payoff")
plt.savefig("payoff.png")
plt.show()
