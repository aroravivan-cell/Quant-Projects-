import math
import yfinance as yf


# STEP 1: GET NIFTY DATA
ticker = yf.Ticker("^NSEI")

# Current NIFTY price
spot_price = ticker.history(period="1d")["Close"].iloc[-1]

print("NIFTY Spot Price =", spot_price)


# STEP 2: INPUT OPTION DETAILS
strike_price = 25000      # Example strike
days_to_expiry = 30
risk_free_rate = 0.06     # 6%

# Assume volatility is 20%
volatility = 0.20

# Convert days to years
T = days_to_expiry / 365


# STEP 3: BUILD CRR TREE
steps = 50

dt = T / steps

u = math.exp(volatility * math.sqrt(dt))
d = 1 / u

p = (math.exp(risk_free_rate * dt) - d) / (u - d)


# STEP 4: STOCK PRICES AT EXPIRY
stock_prices = []

for i in range(steps + 1):

    stock_price = (
        spot_price *
        (u ** (steps - i)) *
        (d ** i)
    )

    stock_prices.append(stock_price)


# STEP 5: CALL OPTION PAYOFF
option_values = []

for stock_price in stock_prices:

    payoff = max(stock_price - strike_price, 0)

    option_values.append(payoff)


# STEP 6: WORK BACKWARDS
for step in range(steps, 0, -1):

    new_values = []

    for i in range(step):

        value = (
            p * option_values[i]
            +
            (1 - p) * option_values[i + 1]
        )

        value = value * math.exp(-risk_free_rate * dt)

        new_values.append(value)

    option_values = new_values


# STEP 7: RESULT
print()
print("CRR Option Price =", round(option_values[0], 2))
