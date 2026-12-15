from db import get_note, delete_note, update_note,create_note,list_notes,get_ko_time



def get():
    """  """
    note_id = input("Input Note Id:")
    note = get_note(note_id)
    print(f"{note['id']}\t{note['title']}\t{note['content']}\t{get_ko_time(note['created_at'])}")

def delete():
    ""
def update():
    ""
    note_id = input("Input Note Id:")
    title = input("Input Title:")
    content = input("Input Content:")
    updated_note = update_note(note_id, title, content)
    print(f"{updated_note['id']}가 수정 완료 되었습니다.")


def create():
    ""
    title = input("Input Title:")
    content = input("Input Content:")
    result = create_note(title, content)
    print(f"{result['title']} 등록 되었습니다.")

def list():
    ""
    for item in list_notes():
        created_at = get_ko_time(item['created_at'])
        print(f" {item['id']}\t{item['title']}\t{item['content']}\t{created_at}")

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