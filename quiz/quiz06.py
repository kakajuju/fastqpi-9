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

from typing import Optional


from fastapi import APIRouter, FastAPI
from pydantic import BaseModel

class Todo(BaseModel):
    id: int
    item: str
    done: bool = False

todo_router = APIRouter()
todo_list: list[Todo] = []

app = FastAPI()
app.include_router(todo_router)


'''
# tood CRUD

POST    /todo           생성(create) 바디 Todo 모델객체
GET     /todo           전체조회(read)
GET     /todo{todo_id}  단건조회(read) (id에 일치하는 todo)
PUT     /todo{todo_id}  수정(updata) 바디 TodoItem (변경할 item 값)
DELETE  /todo{todo_id}  삭제(delete) (id에 일치하는 todo)
DELETE  /todo           전체삭제(delete)

'''
todo_list = [
    Todo(id=1, item="item1"),
    Todo(id=2, item="item2")
]


문제1)
Todo 모델에 done(완료 여부, bool, 기본값 False) 필드를 추가하고
POST /todo, GET /todo, GET /todo/{todo_id} 를 만드세요.


@app.post("/todo")      #POST -> 생성/등록 용도     :POST 요청시 요청 바디 JSON 을 매개변수로 받는다.
def add_todo(todo:dict) -> dict:   # todo: dict 매개변수 -> HTTP Body 에 담긴 JSON 포맷이 dict(딕셔너리) 형태로 들어온다.
    print(todo)
    todo_list.append(todo)
    return {"message": "Todo added 성공"}

@todo_router.get("/todo")
def retrieve_todos() -> dict:
    return {"todos":todo_list}s

'''
@todo_router.get("/todo/{todo_id}")
def get_todo(todo_id: Annotated[int, Path(title="todo 조회시 식별자 id")]) -> dict:
    # todo_id 와 같은 id를 가진 todo return

    for todo in todo_list:
        if todo.id == todo_id:        # model 객체 타입인 경우
        # if todo["id"] == todo_id:       # dict 타입인 경우
            return {"todo":todo}

    return {"message":"일치하는 todo 가 없습니다"}
'''

문제2)
POST /todo 에서 이미 같은 id 가 있으면 추가하지 말고
{"message": "Todo with supplied ID already exists."} 를 응답하세요.

'''
@todo_router.post("/todo")
# def add_todo(todo: dict) -> dict:
def add_todo(todo: Todo) -> dict:   # Todo 객체 기준 검증 id(int) item(str)     <-요청 HTTP body json 포맷
    todo_list.append(todo)
    return {"message":"todo 저장 성공"}
'''

문제3)
GET /todo 에 쿼리 매개변수 done(생략 가능)을 추가해서
/todo?done=true 이면 완료된 것만, false 면 완료 안 된 것만 응답하세요.
'''
@todo_router.get("/todo")
def retrieve_todos() -> dict:
    return {"todos":todo_list}
'''


문제4)
PATCH /todo/{todo_id}/done 요청이 오면 그 todo 의 done 값을 반대로 바꾸세요. (True ↔ False)
응답 : {"message": "Todo status changed.", "todo": 바뀐 todo}

'''

'''

문제5)
id 를 직접 입력하지 않아도 되는 POST /todo/auto 를 만드세요.
바디는 {"item": "..."} 만 받고, id 는 (현재 가장 큰 id + 1) 로 정해서 추가하세요. (목록이 비어있으면 1)

'''

'''