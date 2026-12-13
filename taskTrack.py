import argparse
import json
def add(args):
    pass
def dele(args):
    pass
def update(args):
    pass

def main():
    #ARGS
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers()

    #ADD
    add_parser=subparsers.add_parser("add")
    add_parser.add_argument("desc")
    add_parser.set_defaults(func=add)

    #DELETE
    delete_parser=subparsers.add_parser("delete")
    delete_parser.add_argument("id")
    delete_parser.set_defaults(func=dele)

    #UPDATE
    up_parser=subparsers.add_parser("update")
    up_parser.add_argument("id")
    up_parser.set_defaults(func=update)



    args=parser.parse_args()
    args.func(args)
