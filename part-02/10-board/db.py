import os

from dotenv import load_dotenv
from supabase import create_client
from datetime import datetime, timedelta, timezone

# 상위 과정 폴더에 있는 .env를 읽습니다.
load_dotenv()


class DBError(Exception):
    pass


def get_client():
    url = os.getenv("SUPABASE_URL", "").strip()
    key = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "").strip()
    if not url or not key:
        raise DBError("04의 .env에 Supabase URL과 서버용 키를 입력하세요.")
    try:
        return create_client(url, key)
    except Exception:
        raise DBError("Supabase 연결 설정을 확인하세요.") from None
    
def get_ko_time(str_date):
    kst = timezone(timedelta(hours=9))
    iso_date = datetime.fromisoformat(str_date)
    return iso_date.astimezone(kst).strftime("%Y년%m월%d일 %H:%M:%S")

def get_date_key():
    ""
    kst = timezone(timedelta(hours=9))
    now = datetime.now(kst)
    return now.strftime("%Y%m%d%H%M%S%f")


def get_board(board_id):
    """  """
    try:
        board = get_client().table("board").select("*").eq("id", board_id).execute().data[0]
    except:
        raise Exception("ID 조회 문제 발생")
    return board

def create_board(title, content):
    ""
    record = {
        "id": get_date_key(),
        "title": title,
        "content": content
    }
    # [{}]
    try:
        result = get_client().table("board").insert(record).execute().data[0]
    except:
        raise Exception("입력시 문제 발생")
    return result


def list_boards():
    ""
    # [{}]
    try:
        rows = get_client().table("board").select("*").execute().data
    except:
        raise Exception("조회시 오류")
    return rows

def update_board(board_id, title, content):
    ""
    record = {
        "id": board_id,
        "title": title,
        "content": content
    }
    try:
        board = get_client().table("board").update(record).execute().data[0]
    except:
        raise Exception("수정시 오류")
    return board


def delete_board(board_id):
    ""
    try:
        board = get_client().table("board").delete(board_id).execute().data
    except:
        raise Exception("삭제시 오류")
    return board[0]


