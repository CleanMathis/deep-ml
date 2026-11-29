import numpy as np

def cramers_rule(A, b):
    A = np.asarray(A)
    det = np.linalg.det(A)
    if det ==0:
        return -1 
    sol = []
    for i in range(len(b)):
        a_cop = A.copy()
        a_cop[:, i] = b
        sec_det = np.linalg.det(a_cop)
        sol.append(sec_det/det)
    return sol
