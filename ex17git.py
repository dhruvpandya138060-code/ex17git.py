#a
import sympy as sp 
n, z, a = sp.symbols('n z a') 
x_n = a**n 
X_z = sp.summation(x_n * z**(-n), (n, 0, sp.oo)) 
sp.pprint(X_z, use_unicode=True) 
# simplify 
sp.simplify(X_z) 
#b
import sympy as sp 
n, z = sp.symbols('n z') 
x_list = [1, 2, 3] 
Xz = sum(x_list[k] * z**(-k) for k in range(len(x_list))) 
sp.pprint(Xz, use_unicode=True) 