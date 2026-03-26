import numpy as np


def euler(*,
        x_0 : float, 
        v_0: float, 
        m: float,
        mu: float,
        k: float,
        h: float, 
        num_steps: int) -> tuple[np.ndarray, np.ndarray]:
    """
    Uses Euler's algorithm to compute a discrete approximation to find the solution
    to the equation   
        m * x'' + mu * x' + k * x = 0
    with initial constraints x(0) = x_0 and x'(0) = v_0.

    Returns a vector with the positions at each step
    """
    x_n = np.empty(num_steps + 1)
    v_n = np.empty(num_steps + 1)
    x_n[0] = x_0
    v_n[0] = v_0

    for i in range(num_steps):
        x_n[i+1] = x_n[i] + h * v_n[i]
        v_n[i+1] = v_n[i] - ((mu * v_n[i] + k * x_n[i]) * h / m)

    return x_n, v_n

def rk4(*,
        x_0 : float, 
        v_0: float, 
        m: float,
        mu: float,
        k: float,
        h: float, 
        num_steps: int) -> tuple[np.ndarray, np.ndarray]:
    """
    Uses the Runge-Kutta algorithm with 4 steps to compute a discrete
    approximation to find the solution to the equation   
        m * x'' + mu * x' + k * x = 0
    with initial constraints x(0) = x_0 and x'(0) = v_0.

    Returns a vector with the positions at each step
    """

    def f(xv: np.ndarray) -> np.ndarray:
        # xv : values of x and v for the current iteration
        return np.array([  xv[1], 
                          - (mu * xv[1] + k * xv[0]) / m])
 
    x_n = np.empty(num_steps + 1)
    v_n = np.empty(num_steps + 1)
    x_n[0] = x_0
    v_n[0] = v_0

    for i in range(num_steps):
        current_xv = np.array([   x_n[i],    v_n[i]   ])
        k_1 = f(current_xv)
        k_2 = f(current_xv + (h * k_1 / 2))
        k_3 = f(current_xv + (h * k_2 / 2))
        k_4 = f(current_xv + (h * k_3))

        next_xv = current_xv + (h * (k_1 + 2 * k_2 + 2 * k_3 + k_4) / 6)

        x_n[i+1] = next_xv[0]
        v_n[i+1] = next_xv[1]
    return x_n, v_n
