from db import *


def get():
    """ """
    board_id = input("Input Board Id")
    try:
        board = get_board(board_id)
    except Exception:
        print("조회 시 오류")
        return 
    print(f"{board['id']}\t{board['title']}\t{board['content']}")
   
def delete():
    ""
    board_id = input("Input Board Id")
    try:
        board = delete_board(board_id)
    except Exception:
        print("삭제 시 오류")
        return 
    print(f"{board['id']}\t삭제 되었습니다.")


def update():
    ""
    board_id = input("Input Board Id")
    title = input("Input Title")
    content = input("Input Content")
    try:
        board = update_board(board_id, title, content)
    except Exception:
        print("수정 시 오류")
        return 
    print(f"{board['id']}\t수정 되었습니다.")



def create():
    ""
    title = input("Input Title")
    content = input("Input Content")
    try:
        board = create_board(title, content)
    except Exception:
        print("생성 시 오류")
        return 
    print(f"{board['id']}가 등록 되었습니다.")

def list():
    ""
    try:
        boards = list_boards()
    except Exception:
        print("조회 시 오류")
        return 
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