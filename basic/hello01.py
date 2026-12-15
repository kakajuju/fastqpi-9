
# fastapi 서버 생성 실행

# 실행 (fastapi-9 폴더 경로기준 터미널에서 실행)
# uvicorn basic.hello01:app --reload
#    basic 폴더 안에 hello01.py 파일 안에 있는 app 을 실행
#    --reload : 코드를 저장하면 서버 자동으로 재시작 (개발시...)

# 또는
# fastapi dev basic/hello01.py

# 브라우저에서 접속 경로
# http://127.0.0.1:8000
# http://127.0.0.1:8000/docs    -> Swagger UI : 자동생성된 API 문서 + 테스트
# http://127.0.0.1:8000/redoc   -> ReDoc : 읽기 좋은 API 문서
# http://127.0.0.1:8000/openapi.json -> 문서의 원본 데이터 (OpenAPI 규격)

# 종료 실행중인 터미널 창 Ctrl + C


from fastapi import FastAPI

app= FastAPI()    # FastAPI 앱 객체 : 서버 시작 도입부분  이 객체에 경로 (라우터) 등록

# @app.get("/")    : GET 방식으로 "/" 경로로 요청이 오면 담당 함수를 실행
@app.get("/")
async def welcome() -> dict :   #이 함수를 실행하면 return으로 dict 타입이 반환된다
    return {"message" : "Hello World"}      # FastAPI -> return 시 -> JSON 포맷

@app.get("/Hello")
async def hello():      # 함수안에서 await 를 사용하는 경우.    (이벤트 루프에서 실행)
    return {"message" : "안녕하세요 FastAPI World"}

@app.get("/text")
def text():     #서버내에서 실행이 별도 스레드에서 실행 (독립적으로 실행)
    return "그냥 문자열"

# 리턴 : 문자열, 숫자, 리스트 ... -> JSON 으로 변환되어 반환

@app.get("/numbers")
def numbers():
    return [1,2,3,4]

# async def
# def


# 서버 실행
# 1) uvicorn 8000번 포트로 서버 실행. 요청 대기
# 2) 브라우저 GET / 요청 (request)
# 3) FastAPI 서버가 요청 인식 -> 경로+메서드가 맞는 함수를 찾아서 실행
# 4) 함수 내부 코드 실행 -> return 응답값 반환 처리 -> dict 형태 반환 -> JSON 포맷으로 변환되어 확인
#         응답 상태 코드 HTTP 200 OK
# 5) 등록되지 않는 경로로 요청 -> {"detail":"Not Found"}      응답코드 404 Not Found
