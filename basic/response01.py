# response 응답

# 응답 = 상태코드 + 헤더 + 바디

# FastAPI 응답 기본구조 : return 값을 JSON 변환, 상태코드 200, 헤더 content-type: application/json

# 응답코드 확인 -> 개발자도구 Network

# cd .. 으로 fastapi-9 이동
# fastapi-9 경로 기준으로 uvicorn basic.response01:app --reload

from fastapi import FastAPI, status, Response
from fastapi.responses import JSONResponse, PlainTextResponse, HTMLResponse, RedirectResponse

app = FastAPI()

items = {1:"키보드", 2:"마우스"}

#1. 기본 응답 200OK + JSON
@app.get("/items")
def get_items() -> dict:
    return {"items":items}

#2. 응답 상태코드 지정  status_code=
# 404 200 x
# status 상수 코드
@app.post("/items", status_code= status.HTTP_201_CREATED)
def add_item(name: str) -> dict:
    new_id = max(items) + 1
    items[new_id] = name
    return {"message":"추가 완료", "id":new_id}

# 2-1   삭제
@app.delete("/items/{item_id}", status_code= status.HTTP_204_NO_CONTENT)
def delete_item(item_id:int):
    items.pop(item_id, None)
    # return {"message":"삭제성공"}  - return 궂이 안해도 됨

#3. Response 객체 활용 : 헤더, 쿠키, 상태코드 설정
@app.get("/header")
def with_header(response: Response) -> dict:
    response.headers["X-Message"] = "hello"  #사용자 정의한 커스텀 헤더
    response.set_cookie(key="visited", value="yes") # 쿠키
    return {"messagr":"Cookie Header 응답"}

# 3-1
@app.get("/check/{item_id}")
def check(item_id:int, response:Response) -> dict:
    if item_id not in items: #찾는게 없으면 404로 응답
        response.status_code = status.HTTP_404_NOT_FOUND    #not found
        return {"messagr":"해당 id 아이템 없음"}

    return {"item":items[item_id]}


# 4. 응답 클래스 단위로 직접 반환
@app.get("/json")
def json_response():
    return JSONResponse(
        content={"message":"json response"},
        status_code=status.HTTP_202_ACCEPTED,
        headers={"X-Custom":"fastapi"}
        )

@app.get("/text", response_class=PlainTextResponse)     # content-type: text/plain
def text():
    return "그냥 plain text"

@app.get("/html", response_class=HTMLResponse) # <- 잘 사용 안 함
def html():
    return "<h1>HTML response 활용</h1>"

@app.get("/go") # <- 기억해야함
def go():
    return RedirectResponse(url="/items") # 브라우저가 이 응답을받고 /items 경로로 다시 재 요청 -> 경로이동


# 5. 상태 코드 상수들
print(
    status.HTTP_200_OK, status.HTTP_201_CREATED, status.HTTP_204_NO_CONTENT,
    status.HTTP_303_SEE_OTHER, status.HTTP_307_TEMPORARY_REDIRECT,
    status.HTTP_400_BAD_REQUEST, status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN,
    status.HTTP_404_NOT_FOUND,
    status.HTTP_500_INTERNAL_SERVER_ERROR
)