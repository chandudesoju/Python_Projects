# Simple Calculator
class SimpleCalculator:
    def init(self):
        pass

    def sum_(self,*args):
        if not args:
            return 0

        v1 = 0
        for i in args:
            v1 += i
        return v1

    def diff(self):
        a1 = float(input("Enter a number : "))
        a2 = float(input("Enter another number : "))
        a3 = a1-a2

        if (b:= input("To Subtract more type y :").lower()) != 'y':
            return f"Difference : {a3}"

        while True:
            a4 = float(input("Enter number : "))
            a3 = a3-a4

            if (c:= input("To Subtract more type y :").lower()) != 'y':
                return f"Difference : {a3}"

    def prod(self,*args):
        if not args:
            return 0

        v3=1
        for i in args:
            v3*=i
        return v3

    def div(self,*args):
        if not args:
            return 0

        if len(args) < 2:
            return 'Enter atleast two values'

        result = float(args[0])
        try :
            for i in args[1:]:
                if i == 0:
                    raise ZeroDivisionError("Division by zero is not allowed")
                result /= float(i)
        except ZeroDivisionError as ZDE :
            return f"{ZDE}"

        return result

if __name__ == '__main__' :
    mycalc = SimpleCalculator()

    print(mycalc.sum_(150,5,2,3))
    print(mycalc.diff())
    print(mycalc.prod(10,5,2,3))
    print(mycalc.div(150,5,2,3))
