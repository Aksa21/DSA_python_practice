class Swap_num:
    
    def swap(self,a,b):
        a=a+b
        b=a-b
        a=a-b
        return a,b

if __name__ == "__main__":
    s=Swap_num()
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result=print(s.swap(a,b))

