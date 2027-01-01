
#################### 필요한 
from fastapi import FastAPI, status, Request, Form, HTTPException
from pydantic import BaseModel
from typing import Annotated
from pathlib import Path as FilePath
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

######################## Model 정의
class Todo(BaseModel):
    id: int | None = None       #from 에서 요청시, id 생략가능. TodoForm 따로 확장도 가능
    item: str
    done: bool = False

class TodoItem(BaseModel):
    item: str

class TodoItems(BaseModel):
    todos: list[TodoItem] 
# ㄱㅣ반 DB 역할의 리스트
todo_list = [
    # {"id":1, "item":"환경구축"},
    # {"id":2, "item":"todos api 생성"},
    Todo(id=1, item="item1"),
    Todo(id=2, item="item2")
]
##########################


######################## fastapi app 설정
app = FastAPI()
app.mount("/static", StaticFiles(directory=FilePath(__file__).parent / "static"), name="static")
templates = Jinja2Templates(directory=FilePath(__file__).parent / "templates")
###########################



########################### 경로병 실행 등록
# 생성 성공 후 응답 -> 상태코드 201 Created
@app.post("/todo",status_code=status.HTTP_201_CREATED)
def add_todo(todo: Annotated[Todo, Form()], request:Request) -> dict:   # Todo 객체 기준 검증 id(int) item(str)     <-요청 HTTP body json 포맷

    for t in todo_list:
        if t.id == todo.id: # 아이디 중복
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Todo ID 중복 저장 불가")

    #item 값만 저장된 상태
    # todo.id = len(todo_list) + 1 길이 말고
    # 최대 max 값 + 1
    todo.id = max( (t.id for t in todo_list), default=0) + 1

    #id 값 세팅
    todo_list.append(todo)

    # post 요청시, todo 등록 후 화면을 바로 전달하지 말고!
    # return templates.TemplateResponse(request, "todo.html", {"todos":todo_list})
    return RedirectResponse("/todo", status_code=303)

# /tod?filter=done` / `?filter=todo

@app.get("/todo")
def retrieve_todos(request:Request, filter:str | None = None) -> dict:       #응답모델과 응답데이터가 모양이 다를때 (걸러주기 용도)
    # return {"todos":todo_list} # 기존 todos json 포맷 리턴

    if filter == "done":
        result = [ todo for todo in todo_list if todo.done ] #완료한 항목만
    elif filter == 'todo':
        result = [ todo for todo in todo_list if not todo.done  ]
    else:
        result = todo_list

    total_count = len(todo_list)
    done_count = len([todo for todo in todo_list if todo.done])
    todo_count = total_count - done_count



    #template 화면으로 연결
    return templates.TemplateResponse(request, "todo.html", {
                                                    "todos":result,
                                                    "total_count": total_count,
                                                    "don_count":done_count,
                                                    "todo_count": todo_count})


# thml view 요청시 get or post
@app.post("/todo/{todo_id}/done")
def patch_todo(todo_id:int) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:
            todo.done = not todo.done   # not(True) -> False    not(False) -> True

            return RedirectResponse("/todo", status_code=303)
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="해당 할일 ID가 없습니다.")


@app.post("/todo/{todo_id}/delete")
def delete_todo(todo_id:int) -> dict:

    for todo in todo_list:
        if todo.id == todo_id:
            todo_list.remove(todo)
            return RedirectResponse("/todo", status_code=303)

    raise HTTPException( status_code=status.HTTP_404_NOT_FOUND, detail="해당 ID 없습니다.")

