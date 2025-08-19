import csv
import numpy as np
import pandas as pd
import math

data1 = pd.read_csv("iris.csv")
data = np.array(data1)
k = 3

def classify(data, k):
    x, y = data.shape

    for i in range(k):
        arr = data[np.random.choice(x)]

    for i in range(k):
        centers = data[np.random.choice(x)]
        print(centers)

    lst = []

    for i in range(k):
        lst.append([])

    for i in data:
        d = np.zeros(k)

        for j in range(k):
            arrayj = centers[j]
            p = i - arrayj
            d[j] = np.linalg.norm(abs(p))

        a = np.argmin(d)
        lst[a].append(i)

    for i in range(k):
        lst[i] = np.array(lst[i])

    print(lst)

classify(data, k)