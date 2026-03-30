print("enter marks obtained in 5 subjects:")
M1=int(input())
M2=int(input())
M3=int(input())
M4=int(input())
M5=int(input())
TOTAL=M1+M2+M3+M4+M5
AVG=TOTAL/5
if AVG>=91 and AVG<=100:
    print("A1")
elif AVG>=81 and AVG<=91:
    print("A2")
elif AVG>=71 and AVG<=81:
    print("B1")
elif AVG>=61 and AVG<=71:
    print("B2")
elif AVG>=51 and AVG<=61:
    print("C")  
else:
    print("INVALID INPUT")