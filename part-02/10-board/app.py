from db import *


def get():
    """ """
   
def delete():
    ""

def update():
    ""


def create():
    ""
    title = input("Input Title")
    content = input("Input Content")
    board = create_board(title, content)
    print(f"{board['id']}가 등록 되었습니다.")

def list():
    ""
    boards = list_boards()
    for b in boards:
        ko_time = get_ko_time(b['created_at'])
        print(f"{b['id']}\t{b['title']}\t{b['content']}\t{ko_time}")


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