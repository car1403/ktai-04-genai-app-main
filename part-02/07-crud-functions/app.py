from db import get_note, delete_note, update_note,create_note,list_notes,get_ko_time



def get():
    """  """
    note_id = input("Input Note Id:")
    try:
        note = get_note(note_id)
    except:
        print("해당 ID는 데이터가 존제 하지 않습니다.")
        return

    print(f"{note['id']}\t{note['title']}\t{note['content']}\t{get_ko_time(note['created_at'])}")

def delete():
    ""
    note_id = input("Input Note Id:")
    # {"deleted": True, "id": str(note_id)}
    try:
        result = delete_note(note_id)
    except:
        print("해당 ID로 삭제할 데이터가 없습니다.")
        return    
    print(f"{result['id']} 이 삭제 되었습니다.")

def update():
    ""
    note_id = input("Input Note Id:")
    title = input("Input Title:")
    content = input("Input Content:")
    try:
        updated_note = update_note(note_id, title, content)
    except:
        print("해당 ID를 찾을수 없습니다.")
        return
    print(f"{updated_note['id']}가 수정 완료 되었습니다.")


def create():
    ""
    title = input("Input Title:")
    content = input("Input Content:")
    result = create_note(title, content)
    print(f"{result['title']} 등록 되었습니다.")

def list():
    ""
    try:
        items = list_notes()
    except:
        print(" DB 서버 연결 오류.")
        return
    for item in items:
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