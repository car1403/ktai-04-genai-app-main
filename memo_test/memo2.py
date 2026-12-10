from datetime import datetime

database = list()

def add_memo():       
    # title, content           
    print("Memo 추가 기능 진행")
    title = input("Input Title:")
    content = input("Input Content:")
    # key, title, content, date
    now = datetime.now()
    now_str = now.strftime("%Y년%m월%d일 시간:%H:%M:%S")
    key = now.strftime("%Y%m%d%H%M%S%f")
    memo = {
        "key": key,
        "title": title,
        "content": content,
        "date": now_str
    }
    database.append(memo)
    print("입력 되었습니다.")
def all_memo():
    # for
    print("Memo 조회 기능 진행")
    for memo in database:
        print(f" 번호: {memo['key']} \t 제목: {memo['title']} \t 내용: {memo['content']} \t 일자: {memo['date']} \t")
def del_memo():
    key = input("Input Key:")
    for index, memo in enumerate(database):
        if memo["key"] == key:
            database.pop(index-1)
            print("삭제 완료")
            break
def up_memo():
    print("수정 진행:")
    key = input("Input Key:")
    title = input("Input Title:")
    content = input("Input Content:")
    now = datetime.now()
    now_str = now.strftime("%Y년%m월%d일 시간:%H:%M:%S")
    update_memo = {
        "key": key,
        "title": title,
        "content": content,
        "date": now_str
    }
    for index, memo in enumerate(database):
        if memo["key"] == update_memo["key"]:
            database[index] = update_memo
            print("수정 완료")
            break



def app():
    while True:
       cmd = input("Input Command:(q,add,all,del,up)")
       if cmd == "q":
           break
       elif cmd == "add":
            add_memo()
       elif cmd == "all":
            all_memo()
       elif cmd == "del":
            del_memo()
       elif cmd == "up":
            up_memo()

if __name__ == "__main__":
    app()