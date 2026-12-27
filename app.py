serving=True
total100=0
total50=0
total10=0

while serving:
    name=(input("enter the name"))
    amount=(int(input("enter the amount")))
    if amount<=0:
        print("invalid amount")
        continue
    indx=1
    reamining=amount
    while indx<=3:
        if indx==1:
            value=100
        elif indx==2:
            value=50
        else:
            value=10
        count=reamining//value
        if count>0:
            print(count,"x",value,"notes=",count*value)
            reamining= reamining-count*value
            print("reaamining amount is ",reamining)
            if value==100:
                total100=total100+count
            elif value==50:
                total50=total50+count
            else:
                total10=total10+count
        indx=indx+1
    customer=(input("next constumer(yes/no)"))
    if customer=="no":
        serving=False