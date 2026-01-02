import numpy as np
 
S0 = 25758    #INITIAL STOCK PRICE
K = 25050     #STRIKE PRICE 
T = 1/12       #TIME TO MATURITY IN YEARS
r = 0.07    #ANNUAL RISK FREE RATE
N = 500       #NUMBER OF TIME STEPS 
vol= 0.096    #volatility(sigma) of the option price
opttype = 'C' #OPTION TYPE 'C'

def binomial_tree_fast(K,T,S0,r,N,vol,opttype='C'):
    #precompute constants
    dt = T/N
    u = np.exp(vol*(np.sqrt(dt)))     #up-factor in binomial models
    d = 1/u     #ENSURE RECOMBINING TREE
    q = (np.exp(r*dt)-d) / (u-d)
    disc = np.exp(-r*dt)


    #initialize asset prices at maturity - time step N
    C = S0*d**(np.arange(N,-1,-1)) * u ** (np.arange(0,N+1,1))

    #initialize option values at maturity 
    C = np.maximum( C-K , np.zeros(N+1))

    #step backwards through tree 
    for i in np.arange(N,0,-1):
        C = disc * (q * C[1:i+1] + (1-q) * C[0:i] )

    return C[0]


print(binomial_tree_fast(K,T,S0,r,N,vol,opttype='C'))
# Test with increasing steps to see convergence
for N in [3, 50, 100, 1000]:
    price = binomial_tree_fast(K=100, T=1, S0=100, r=0.06, N=N, vol=0.2, opttype='C')
    print(f"Steps: {N}, Price: {price:.4f}")