'''
[FastAPI 퀴즈6 - todo CRUD 확장]


실행 : uvicorn quiz.quiz06:app --reload
todos 폴더의 todo CRUD 를 참고해서 한 파일로 만드세요.


문제1)
Todo 모델에 done(완료 여부, bool, 기본값 False) 필드를 추가하고
POST /todo, GET /todo, GET /todo/{todo_id} 를 만드세요.


문제2)
POST /todo 에서 이미 같은 id 가 있으면 추가하지 말고
{"message": "Todo with supplied ID already exists."} 를 응답하세요.


문제3)
GET /todo 에 쿼리 매개변수 done(생략 가능)을 추가해서
/todo?done=true 이면 완료된 것만, false 면 완료 안 된 것만 응답하세요.


문제4)
PATCH /todo/{todo_id}/done 요청이 오면 그 todo 의 done 값을 반대로 바꾸세요. (True ↔ False)
응답 : {"message": "Todo status changed.", "todo": 바뀐 todo}


문제5)
id 를 직접 입력하지 않아도 되는 POST /todo/auto 를 만드세요.
바디는 {"item": "..."} 만 받고, id 는 (현재 가장 큰 id + 1) 로 정해서 추가하세요. (목록이 비어있으면 1)
'''

from typing import Optional, Annotated

from fastapi import APIRouter, FastAPI, Path, Query
from pydantic import BaseModel


'''
# tood CRUD

POST    /todo           생성(create) 바디 Todo 모델객체
GET     /todo           전체조회(read)
GET     /todo{todo_id}  단건조회(read) (id에 일치하는 todo)
PUT     /todo{todo_id}  수정(updata) 바디 TodoItem (변경할 item 값)
DELETE  /todo{todo_id}  삭제(delete) (id에 일치하는 todo)
DELETE  /todo           전체삭제(delete)

'''


# ※ 같은 메서드 + 같은 경로를 두 번 등록하면 "먼저(위에) 등록된 것만" 동작한다.
#    문제2(POST /todo), 문제3(GET /todo)은 문제1의 같은 경로를 확장한 풀이라서
#    서버를 실행하면 문제1 버전이 응답한다.
#    문제2/3 버전을 확인하려면 문제1의 해당 @todo_router 줄 앞에 # 을 붙여 끄고 실행한다.

todo_router = APIRouter()


# 문제1)
# Todo 모델에 done(완료 여부, bool, 기본값 False) 필드를 추가하고
# POST /todo, GET /todo, GET /todo/{todo_id} 를 만드세요.

class Todo(BaseModel):
    id: int
    item: str
    done: bool = False          # 기본값이 있으면 바디에 없어도 False 로 채워진다


# DB 대용 데이터 : Todo 클래스를 만든 "뒤에" 써야 Todo(...) 를 호출할 수 있다
todo_list: list[Todo] = [
    Todo(id=1, item="item1"),
    Todo(id=2, item="item2")
]


@todo_router.post("/todo")
def add_todo_q1(todo: Todo) -> dict:
    todo_list.append(todo)
    return {"message": "Todo added successfully."}


@todo_router.get("/todo")
def retrieve_todos_q1() -> dict:
    return {"todos": todo_list}


@todo_router.get("/todo/{todo_id}")
def get_todo(todo_id: Annotated[int, Path(title="todo 조회시 식별자 id")]) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:        # model 객체 타입인 경우
            return {"todo":todo}

    return {"message":"일치하는 todo 가 없습니다"}


# 문제2)
# POST /todo 에서 이미 같은 id 가 있으면 추가하지 말고
# {"message": "Todo with supplied ID already exists."} 를 응답하세요.

@todo_router.post("/todo")
def add_todo_q2(todo: Todo) -> dict:
    for t in todo_list:
        if t.id == todo.id:     # 같은 id 가 이미 있으면 여기서 끝
            return {"message": "Todo with supplied ID already exists."}

    todo_list.append(todo)      # for 를 다 돌았는데 없으면 추가
    return {"message": "Todo added successfully."}


# 문제3)
# GET /todo 에 쿼리 매개변수 done(생략 가능)을 추가해서
# /todo?done=true 이면 완료된 것만, false 면 완료 안 된 것만 응답하세요.

@todo_router.get("/todo")
def retrieve_todos_q3(done: Annotated[Optional[bool], Query()] = None) -> dict:
    if done is None:            # 쿼리가 없으면 전체
        return {"todos": todo_list}

    return {"todos": [t for t in todo_list if t.done == done]}


# 문제4)
# PATCH /todo/{todo_id}/done 요청이 오면 그 todo 의 done 값을 반대로 바꾸세요. (True ↔ False)
# 응답 : {"message": "Todo status changed.", "todo": 바뀐 todo}

@todo_router.patch("/todo/{todo_id}/done")
def toggle_done(todo_id: int) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:
            todo.done = not todo.done       # True ↔ False
            return {"message": "Todo status changed.", "todo": todo}

    return {"message": "일치하는 todo 가 없습니다"}


# 문제5)
# id 를 직접 입력하지 않아도 되는 POST /todo/auto 를 만드세요.
# 바디는 {"item": "..."} 만 받고, id 는 (현재 가장 큰 id + 1) 로 정해서 추가하세요. (목록이 비어있으면 1)

class TodoItem(BaseModel):      # id 없이 item 만 받는 바디
    item: str


@todo_router.post("/todo/auto")
def add_todo_auto(todo_item: TodoItem) -> dict:
    # 목록이 비어 있으면 max() 가 에러 → default=0 으로 처리해서 첫 id 는 1
    new_id = max((t.id for t in todo_list), default=0) + 1
    new_todo = Todo(id=new_id, item=todo_item.item)
    todo_list.append(new_todo)
    return {"message": "Todo added successfully.", "todo": new_todo}


# ---------- 앱 ----------
# 라우트를 모두 만든 뒤 맨 아래에서 앱에 등록한다
app = FastAPI()
app.include_router(todo_router)
