while (True):
    print("1. Find area of circle")
    print("2. Find area of triangle")
    print("3. Find area of square")
    print("4. Find area of rectangle")
    print("Enter choice(1-4): ")
    choice=int(input())
    if choice>4:
        break
    if choice==1:
        print("Circle")
        r=int(input("Enter the r : "))
        pi=3.14
        area1=pi*r*r
        print("Area of Circle is = ",area1)
    elif choice==2:
        print("Triangle")
        l=int(input("Enter the l : "))
        area2=l*l*l
        print("Area of Triangle is = ",area2)
    elif choice==3:
        print("Square")
        l=int(input("Enter the l : "))
        area4=l*l
        print("Area of Square is = ",area4)
    elif choice==4:
        print("Rectangle")
        l=int(input("Enter the l : "))
        b=int(input("Enter the b : "))
        area3=l*b
        print("Area of Rectangle is = ",area3)
