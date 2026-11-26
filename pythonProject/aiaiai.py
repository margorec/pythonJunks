from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
import numpy as np

X = np.array([
    [0, 0, 255], [10, 0, 255], [0, 10, 255], [0, 0, 127], [0, 0, 16], [50, 50, 51],
    [10, 10, 0], [100, 100, 99], [255, 0, 0], [255, 255, 250], [0, 0, 0], [255, 10, 0],
    [100, 230, 45], [100, 100, 45], [34, 12, 6], [43, 80, 120], [0, 0, 1], [0, 100, 200]

])

y = np.array([
    1, 1, 1, 1, 1, 1,
    0, 0, 0, 0, 0, 0,
    0, 0, 0, 1, 1, 1
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Trening: ", X_train)
print("Odpowiedzi ", y_train)

model = LogisticRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)[:, 1]


print("Etykiety testowe: ", y_test)
print("Predykcje modelu: ", predictions)
print("Prawdopodobieństwa:", np.round(probabilities, 2))
print(f"Celność (accuracy): {accuracy_score(y_test, predictions):.0%}")

# 5. Predykcja dla pojedynczego nowego dźwięku (kształt musi być 2D: (1, liczba_cech))
nowy_kolor = np.array([[34, 36, 38]])
print("Nowy kolor -> klasa:", model.predict(nowy_kolor)[0],
      "| pewność:", f"{model.predict_proba(nowy_kolor)[0][1]:.0%}")