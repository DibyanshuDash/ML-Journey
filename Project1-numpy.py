import numpy as np

marks = np.random.randint(50,100,50)

Sorted=np.sort(marks)
for i in range(len(marks)-1,len(marks)-6,-1):
    print(Sorted[i])




