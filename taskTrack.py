import argparse
import json
from datetime import datetime,timezone
from tabulate import tabulate

def add(args):
    with open("data.json","r") as f:
        data=json.load(f)
    tasks=data["tasks"]

    task_id=max((task["id"] for task in tasks),default=0)+1
    task_desc = args.description
    now = datetime.now(timezone.utc).isoformat()

    task={
        "id":task_id,
        "description":task_desc,
        "status":"todo",
        "createdAt":now,
        "updatedAt":now
    }
    tasks.append(task)

    with open("data.json","w") as f:
        json.dump(data,f,indent=4)
    print("Added")

def dele(args):
    with open("data.json","r") as f:
        data=json.load(f)
    tasks=data["tasks"]
    #note
    index=next(i for i,d in enumerate(tasks) if d.get("id")==int(args.id))
    tasks.pop(index)

    with open("data.json","w") as f:
        json.dump(data,f,indent=4)
def update(args):
    with open("data.json","r") as f:
        data=json.load(f)
    tasks=data["tasks"]

    index = next(i for i,d in enumerate(tasks) if d.get("id")==int(args.id))
    tasks[index]["description"]=args.description

    tasks[index]["updatedAt"]=datetime.now(timezone.utc).isoformat()

    with open("data.json","w") as f:
        json.dump(data,f,indent=4)

def mark_prog(args):
    with open("data.json","r") as f:
        data=json.load(f)
    tasks=data["tasks"]
    index = next(i for i,d in enumerate(tasks) if d.get("id")==int(args.id))
    tasks[index]["status"]="in progress"
    tasks[index]["updatedAt"]=datetime.now(timezone.utc).isoformat()

    with open("data.json","w") as f:
        json.dump(data,f,indent=4)

def mark_done(args):
    with open("data.json","r") as f:
        data=json.load(f)


    tasks=data["tasks"]
    index=next(i for i,d in enumerate(tasks) if d.get("id")==int(args.id))
    tasks[index]["status"]="done"
    tasks[index]["updatedAt"]=datetime.now(timezone.utc).isoformat()

    with open("data.json","w") as f:
        json.dump(data,f,indent=4)

def lis(args):
    with open("data.json","r") as f:
        data = json.load(f)
    tasks=data["tasks"]
    rows = [[task["id"],task["description"],task["status"],task["createdAt"],task["updatedAt"]] for task in tasks]

    print(tabulate(rows,headers=["ID","TASK","STATUS","CREATED AT","UPDATED AT"],tablefmt="grid"))
    # print(tabulate([tasks.values()],headers=["ID","TASK","STATUS","CREATED AT","UPDATED AT"],tablefmt="grid"))
    

def main():
    #ARGS
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers()

    #ADD
    add_parser=subparsers.add_parser("add")
    add_parser.add_argument("description")
    add_parser.set_defaults(func=add)

    #DELETE
    delete_parser=subparsers.add_parser("delete")
    delete_parser.add_argument("id")
    delete_parser.set_defaults(func=dele)

    #UPDATE
    up_parser=subparsers.add_parser("update")
    up_parser.add_argument("id")
    up_parser.add_argument("description")
    up_parser.set_defaults(func=update)

    #MARK IN PROGRESS
    prog_parser=subparsers.add_parser("mark-in-progress")
    prog_parser.add_argument("id")
    prog_parser.set_defaults(func=mark_prog)

    #MARK DONE
    done_parser=subparsers.add_parser("mark-done")
    done_parser.add_argument("id")
    done_parser.set_defaults(func=mark_done)

    #PRINT LIST
    list_parser=subparsers.add_parser("list")
    list_parser.set_defaults(func = lis)

    args=parser.parse_args()
    args.func(args)

if __name__=="__main__":
    main()