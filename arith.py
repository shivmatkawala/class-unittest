# create a class called ArithmeticOperations
# taking properties
# implement all arithmetic operations methods
# using unittest module test the class

class Arith_Ops:
    ops_type = 'Arithmetic'
    
    def __init__(self, num1, num2):
        self.__num1 = num1
        self.__num2 = num2
        
    def addition(self):
        return self.__num1 + self.__num2
    
    def substract(self):
        return self.__num1 - self.__num2
    
    def multiply(self):
        return self.__num1 * self.__num2
    
    def true_div(self):
        return self.__num1 / self.__num2
    
    def floor_div(self):
        return self.__num1 // self.__num2
    
    def mod_ops(self):
        return self.__num1 % self.__num2
  
    