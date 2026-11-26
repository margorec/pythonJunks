import matplotlib.pyplot as plt


a = -3
b = 6

x = range(-100, 100)
y = []

for element in x:
    y.append(element * a + b)

plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Funkcja a*x+b')
plt.show()