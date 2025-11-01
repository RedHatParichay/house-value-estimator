from sklearn.datasets import load_iris
iris = load_iris()
print(list(iris.target_names))

from sklearn import tree
classifer = tree.DecisionTreeClassifier()
classifer = classifer.fit(iris.data, iris.target)
print(classifer.predict([[5.0, 3.5, 1.4, 0.2]]))