import matplotlib.pyplot as plt, os
def plot(errors):
    os.makedirs("outputs",exist_ok=True)
    plt.figure()
    plt.hist(errors)
    plt.title("Error Distribution")
    plt.savefig("outputs/error.png")
    plt.close()
