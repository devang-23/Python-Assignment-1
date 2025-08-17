#7.When should we use the decimal module instead of float?
'''Use float when you need speed and slight rounding errors don’t matter (like in graphics, physics simulations).
Use decimal when you need exact decimal representation — especially in finance, money, and precision-sensitive work.'''
from decimal import Decimal
print(1.1 + 2.2 ) #float
x=Decimal('1.1')
y=Decimal('2.2')
print(x+y) 
