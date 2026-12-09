from datetime import datetime

database = list()

def app():
    while True:
       cmd = input("Input Command:(q,add,all)")
       if cmd == "q":
           break
       elif cmd == "add":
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
       elif cmd == "all":
           # for
           print("Memo 조회 기능 진행")
           for memo in database:
               print(f" 번호: {memo['key']} \t 제목: {memo['title']} \t 내용: {memo['content']} \t 일자: {memo['date']} \t")
       # 삭제 처리 
       # 메모의 메모 번호를 입력 받으면 해당 메모 건을 삭제
       elif cmd == "del":
            key = input("Input Key:")
            for index, memo in enumerate(database):
                if memo["key"] == key:
                    database.pop(index-1)
                    print("삭제 완료")
                    break

if __name__ == "__main__":
    app()