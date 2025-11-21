from sklearn.datasets import load_iris
dados = load_iris()
X = dados.data
y = dados.target

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2
)

from sklearn.tree import DecisionTreeClassifier
modelo = DecisionTreeClassifier()
modelo.fit(X_train, y_train)

from sklearn.metrics import accuracy_score
prev = modelo.predict(X_test)
print("Acurácia:", accuracy_score(y_test, prev))

modelo.feature_importances_
