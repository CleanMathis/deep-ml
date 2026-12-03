import numpy as np

def conjugate_gradient(A, b, n, x0=None, tol=1e-8):
    """
    Solve the system Ax = b using the Conjugate Gradient method.

    :param A: Symmetric positive-definite matrix
    :param b: Right-hand side vector
    :param n: Maximum number of iterations
    :param x0: Initial guess for solution (default is zero vector)
    :param tol: Convergence tolerance
    :return: Solution vector x
    """
    if x0 is None:
        x0 = np.zeros(b.size)
    # Your code here
    r0 = b - A @x0
    p0 = r0

    for i in range(n):
        dotAp = np.dot(A, p0)      
        a = (r0.T @ r0)/ (p0.T @ dotAp)
        dotap = np.dot(a, p0)
        x1 = x0 + dotap
        r1 = r0 - a * dotAp
        if np.linalg.norm(r1) < tol:
            return x1
        ß0 = (r1.T @ r1) /(r0.T @ r0)
        p1 = r1 + ß0 * p0
        r0 = r1
        p0 = p1
        x0 = x1
    return x0