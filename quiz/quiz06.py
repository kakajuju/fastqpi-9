# [FastAPI 퀴즈6 - todo CRUD 확장]
#
# 실행 : uvicorn quiz.quiz06:app --reload
# todos 폴더의 todo CRUD 를 참고해서 한 파일로 만드세요.

from typing import Annotated, Optional

from fastapi import APIRouter, FastAPI, Path
from pydantic import BaseModel


todo_router = APIRouter()


# 문제1)
# Todo 모델에 done(완료 여부, bool, 기본값 False) 필드를 추가하고
# POST /todo, GET /todo, GET /todo/{todo_id} 를 만드세요.

class Todo(BaseModel):
    id: int
    item: str
    done: bool = False



todo_list: list[Todo] = []



# 생성 : POST /todo1
@todo_router.post("/todo1")
def add_todo1(todo: Todo) -> dict: 
    todo_list.append(todo)
    return {"message": "todo 저장 성공"}


# 전체 조회 : GET /todo1
@todo_router.get("/todo1")
def retrieve_todos1() -> dict:
    return {"todos": todo_list}


# 단건 조회 : GET /todo/1
@todo_router.get("/todo/{todo_id}")
def get_todo(todo_id: Annotated[int, Path(title="todo 조회시 식별자 id")]) -> dict:
    # todo_id 와 같은 id를 가진 todo return
    for todo in todo_list:
        if todo.id == todo_id:
            return {"todo": todo}

    return {"message": "일치하는 todo 가 없습니다"}


# 문제2)
# POST /todo 에서 이미 같은 id 가 있으면 추가하지 말고
# {"message": "Todo with supplied ID already exists."} 를 응답하세요.

@todo_router.post("/todo2")
def add_todo2(todo: Todo) -> dict:
    for saved in todo_list:
        if saved.id == todo.id:
            return {"message": "Todo with supplied ID already exists."}

    # 반복문을 끝까지 돌았다 = 중복 없음 → 이때만 추가
    todo_list.append(todo)
    return {"message": "todo 저장 성공"}


# 문제3)
# GET /todo 에 쿼리 매개변수 done(생략 가능)을 추가해서
# /todo?done=true 이면 완료된 것만, false 면 완료 안 된 것만 응답하세요.

# 문제1 의 GET /todo1 에 done 쿼리 매개변수를 더한 버전 : GET /todo3   GET /todo3?done=true
# 경로에 없는 기본 타입(bool) → 쿼리 매개변수, 기본값 None → 생략 가능
@todo_router.get("/todo3")
def retrieve_todos3(done: Optional[bool] = None) -> dict:

    if done is None:
        return {"todos": todo_list}

    return {"todos": [todo for todo in todo_list if todo.done == done]}


# 문제4)
# PATCH /todo/{todo_id}/done 요청이 오면 그 todo 의 done 값을 반대로 바꾸세요. (True ↔ False)
# 응답 : {"message": "Todo status changed.", "todo": 바뀐 todo}

@todo_router.patch("/todo/{todo_id}/done")
def toggle_todo_done(todo_id: int) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:
            todo.done = not todo.done   # True ↔ False
            return {"message": "Todo status changed.", "todo": todo}

    return {"message": "일치하는 todo 가 없습니다"}


# 문제5)
# id 를 직접 입력하지 않아도 되는 POST /todo/auto 를 만드세요.
# 바디는 {"item": "..."} 만 받고, id 는 (현재 가장 큰 id + 1) 로 정해서 추가하세요. (목록이 비어있으면 1)

class TodoItem(BaseModel):
    item: str


@todo_router.post("/todo/auto")
def add_todo_auto(todo_data: TodoItem) -> dict:
    # 목록이 비어 있으면 max() 가 에러 → default=0 으로 두면 0 + 1 = 1
    new_id = max((todo.id for todo in todo_list), default=0) + 1

    todo = Todo(id=new_id, item=todo_data.item)
    todo_list.append(todo)
    return {"message": "todo 저장 성공", "todo": todo}



app = FastAPI()
app.include_router(todo_router)
