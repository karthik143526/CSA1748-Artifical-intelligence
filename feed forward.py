
def sigmoid(x):
    return 1 / (1 + (2.71828 ** -x))
x1 = float(input("Enter input 1: "))
x2 = float(input("Enter input 2: "))
w1 = 0.5
w2 = -0.6
w3 = 0.8
w4 = 0.2
w5 = 0.3
w6 = -0.7
h1 = x1 * w1 + x2 * w2
h1_out = sigmoid(h1)
h2 = x1 * w3 + x2 * w4
h2_out = sigmoid(h2)
out = h1_out * w5 + h2_out * w6
final_output = sigmoid(out)
print("\nHidden neuron outputs:", h1_out, h2_out)
print("Final output:", final_output)
