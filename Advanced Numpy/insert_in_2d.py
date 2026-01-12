import numpy as np
arr_2d=np.array([[10,12,20],[30,40,60]])
print(arr_2d)
new_arr_2d=np.insert(arr_2d,2,[10,30,70],axis=0)
print(new_arr_2d)