"""
Model SECIR: Susceptible-Exposed-Content Maker-Infected-Recovery
Untuk analisis pengaruh media sosial terhadap kondisi mental
"""

from sympy import symbols, Matrix


class SECIRModel:
    """
    Kelas untuk model SECIR
    """
    
    def __init__(self):
        # Definisi parameter simbolik
        self.mu, self.beta, self.epsilon, self.delta = symbols('mu beta epsilon delta')
        self.tau, self.gamma, self.rho = symbols('tau gamma rho')
        self.S, self.alpha1, self.alpha2 = symbols('S alpha1 alpha2')
        self.pi, self.N = symbols('pi N')
        
    def get_matrix_A(self):
        """
        Mengembalikan matriks A dari state space model
        """
        A = Matrix([
            [-self.mu, 0, -self.S*self.alpha1, -self.S*self.alpha2, 0],
            [0, -(self.mu + self.beta + self.epsilon), 
             self.S*self.alpha1, self.S*self.alpha2, 0],
            [0, self.beta, -(self.mu + self.delta + self.tau), self.rho, 0],
            [0, self.epsilon, self.tau, -(self.mu + self.gamma + self.rho), 0],
            [0, 0, self.delta, self.gamma, -self.mu]
        ])
        return A
    
    def get_matrix_B(self):
        """
        Mengembalikan matriks B (input control)
        """
        B = Matrix([
            [0],
            [0],
            [0],
            [-1],
            [1]
        ])
        return B
    
    def get_matrix_C(self):
        """
        Mengembalikan matriks C (output observation)
        """
        C = Matrix([[0, 0, 0, 1, 0]])
        return C
    
    def equilibrium_disease_free(self):
        """
        Menghitung titik ekuilibrium bebas penyakit
        """
        S_star = (self.pi * self.N) / self.mu
        E_star = 0
        C_star = 0
        I_star = 0
        R_star = 0
        
        return {
            'S': S_star,
            'E': E_star,
            'C': C_star,
            'I': I_star,
            'R': R_star
        }
