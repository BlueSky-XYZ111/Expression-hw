class Expression :

    def __init__(self , num1 , num2 , num3):
        self.number1 = num1
        self.number2 = num2
        self.number3 = num3 

    def added_poly(self):
        sum = self.number1 + self.number2 + self.number3
        print(sum)
     
    def quadratic_eq(self):
        eq = self.number1 * self.number1 + 2 * self.number1 * self.number2 + self.number2 * self.number2
        print(f"For x = {self.number1} and y = {self.number2} : \n x^2 + 2xy + y^2 is given as = \n {self.number1}^2 + 2({self.number1})({self.number2}) + {self.number2}^2 \n = {eq}")

exp1 = Expression(2, 5 , 3)
exp1.added_poly()
print("\n")
exp1.quadratic_eq()

print("\n")
print("For the second one : \n")
print("\n")

exp2 = Expression(2 , 8 , 0.5)
exp2.quadratic_eq()
print("\n")
exp2.added_poly()

    


        