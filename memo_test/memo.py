from datetime import datetime

def app():
    while True:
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
        print(memo)

if __name__ == "__main__":
    app()