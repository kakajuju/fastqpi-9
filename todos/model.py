
from pydantic import BaseModel

class Todo(BaseModel):
    id: int | None = None       #from 에서 요청시, id 생략가능. TodoForm 따로 확장도 가능
    item: str

    #문서(/docs)에 보여둘 데이터 예시
    #속성 설정
    model_config = {
        "json_schema_extra":{
            "example":[
                {"id":3, "item":"BE테스트"}
            ]
        }
    }


#수덩 요청시 데이터 받은 바디 : item 만
class TodoItem(BaseModel):
    item: str

    model_config = {
            "json_schema_extra":{
                "example":[
                    {"item":"요청시 item 이름 작성"}
                ]
            }
        }

class Item(BaseModel):
    item: str
    status: str

class TodoNested(BaseModel):
    id: int
    item: Item

# 응답 모델 GET todo 목록 조회 응답
# 응답하는 바디 모양을 정하는 역할
class TodoItems(BaseModel):
    todos: list[TodoItem]       # TodoItem 의 리스트 id제외하고 item만 전달

    model_config = {
        "json_schema_extra":{
            "example":[
                {"todos":[ {"item":"요청시 item 이름 작성"}, {"item":"예시 할일"} ]}
            ]
        }
    }

class TodoSingleItem(BaseModel):
    todo: Todo # TodoItem <- 아이템만 갖고싶으면

class Message(BaseModel):
    message:str