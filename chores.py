total=3
task=1

while task<=total:
    if task == 1:
        chore=("make your bed")
    elif task==2:
        chore=("make your food")
    else:
        chore=("do your study")
    compluslion = (input(f"have you completed{chore}"))
    if compluslion== ("yes"):
        task=task+1
    else:
        print("complete this task first")    
