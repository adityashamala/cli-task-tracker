import json
i=0;
def add(i,status):
    values={
        "id":i,
        "status":status
    }
    i+=1
    with open("data.json", "a") as file:
        json.dump(values, file)
add(i,"done")