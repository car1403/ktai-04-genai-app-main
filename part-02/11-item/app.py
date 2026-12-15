from db import *


def get():
    """ """
   
def delete():
    ""

def update():
    ""


def create():
    ""
  

def list():
    ""

def app():
    while True:
        print("Item CRUD Program")
        cmd = input("input cmd(g,d,u,c,l):")
        if cmd == "g":
            "GET"
            get()
        elif cmd == "d":
            "DELETE"
            delete()
        elif cmd == "u":
            "UPDATE"
            update()
        elif cmd == "c":
            "CREATE"
            create()
        elif cmd == "l":
            "LIST"
            list()



if __name__ == "__main__":
    app()