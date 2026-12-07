class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places
        
        x = init  
        obj = x ** 2 
        for i in range(iterations): 
            df_dx = 2 * x 
            x = x - learning_rate * df_dx
            obj = x ** 2

        return round(x, 5)

