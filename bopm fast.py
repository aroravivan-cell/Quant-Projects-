import math

def binomial_call_price(S0, K, T, r, N, vol):
    """
    Price a European call option using a binomial tree.

    S0  = starting stock price
    K   = strike price
    T   = time to expiry 
    r   = risk-free interest rate 
    N   = number of steps to chop time into
    vol = volatility 
    """

     
    dt = T / N                       
    u = math.exp(vol * math.sqrt(dt))  
    d = 1 / u                        
    q = (math.exp(r * dt) - d) / (u - d)  
    discount = math.exp(-r * dt)     

    # 2. Find every possible stock price at expiry.
    #    After N steps, a price with j up-moves has (N - j) down-moves.
    prices = []
    for j in range(N + 1):
        stock_price = S0 * (u ** j) * (d ** (N - j))
        prices.append(stock_price)

    # 3. Turn each final stock price into the option's payoff.
    values = []
    for price in prices:
        payoff = max(price - K, 0)
        values.append(payoff)

    # 4. Walk backwards through the tree, one step at a time.
    for step in range(N):
        new_values = []
        for i in range(len(values) - 1):
            down = values[i]
            up = values[i + 1]
            node_value = discount * (q * up + (1 - q) * down)
            new_values.append(node_value)
        values = new_values

    return values[0]


price = binomial_call_price(S0=25758, K=25050, T=1/12, r=0.07, N=500, vol=0.096)
print(f"Option price: {price:.4f}")

for N in [3, 50, 100, 1000]:
    price = binomial_call_price(S0=100, K=100, T=1, r=0.06, N=N, vol=0.2)
    print(f"Steps: {N}, Price: {price:.4f}")
