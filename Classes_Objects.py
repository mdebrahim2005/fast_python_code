
class hablu:
    car = "Toyota"
    number = ""
    subject = ""

    
a=hablu()
a.number = "01700000000"
print(a.number)

# Inheritance

class dad:
    car = "BMW"
    house = "Villa"
    phone ="iphone 17 pro max"
    taka = 1000000

class kaka(dad):
    bike = "Yamaha R15"
    laptop = "MacBook Pro"
    watch = "Rolex"
    taka = 500000
x = kaka()

print(x.car)   


class son1(dad):
    bike = "Honda"
    laptop = "Dell"
    watch = "Casio"
    taka = 300000
class son2(son1):
    bike = "Suzuki"
    laptop = "HP"
    gf = "tisha"
    taka = 200000

class son3(son2):
    bike = "KTM"
    taka = 100000

s = son3()
print(s.house)    
print(s.gf)    
print(s.laptop)    