S={"Raj","Aman","Raju","Vikas","Raj","Aman"}
print(S)

S.add("Tanish")
S.add("Yuraj")
print(S)

D={"Amit":85,"Raju":65,"Suryansh":90,"Vikas":50}
for j in D:
    if(D[j]>=75):
        print(j," Distinction")
    elif(D[j]>=60):
        print(j," Pass")
    else:
        print(j," Fail")