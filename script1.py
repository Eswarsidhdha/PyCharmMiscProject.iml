tlst=[]
n=int(input("Enter the number of days:"))
i=0
while i<n:
    temp = int(input(f"Enter temperature of day {i + 1}: "))
    tlst[n].append(temp)
    i=i+1
    print(tlst)
    print("avg temp is",sum(tlst)/len(tlst))
    print("min temp is",min(tlst))
    print("max temp is",max(tlst))
    i=0
    while i<n:
        if tlst[i]<=20:
            print(i,"cold day")
        elif tlst[i]>20 and tlst[i]<=30:
            print(i,"plesent day")
        else:
            print(i,"hot day")
        i=i+1
 