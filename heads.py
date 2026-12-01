import math

n = 10
p = 0.5

probability = 0

for k in range(2, 5):
    pmf = math.comb(n, k) * (p ** k) * ((1-p) ** (n-k))
    probability += pmf

print("Probability:", probability)
print("Percentage:", probability * 100, "%")