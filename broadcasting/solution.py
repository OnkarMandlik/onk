import numpy as np
prices=np.array([10,20,30])
discount=10
final_price=prices-(prices*(discount/100))
print(final_price)
