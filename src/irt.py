import numpy as np
def prob(theta,b):
    return 1/(1+np.exp(-(theta-b)))
def estimate(responses,difficulties):
    theta=0
    for _ in range(40):
        grad=sum((r-prob(theta,b)) for r,b in zip(responses,difficulties))
        theta+=0.05*grad
    return theta
