
# 간단한 todo API

# 실행 todos 폴더로 이동해서 서버 실행
# 해당 폴더 경로를 시작점 기준으로 다른 모듈을 import 수행
'''
 터미널에서 현재 경로가 D:\study_9\fastapi-9라면 다음 순서로 실행
 cd todos
 uvicorn api:app --reload
'''

from fastapi import FastAPI
from todo import todo_router    #todo 폴더기준 실행 -> 동일경로에 todo.py

# api.py : FastAPI 앱 생성 + 경로별 라우터를 등록하는 시작파일

# todo.py : todo 관련 라누트 파일
# xxx.py
# zzz.py

app = FastAPI()

app.include_router(todo_router) #todo 라우터를 등록

# app.include_router(todo_router, prefix="/api", tags=["todo"])
# 127.0.0.1:8000/api/todo <-  prefix가 붙으면


@app.get("/")
def welcome() -> dict:
    return {"message":"todo app"}
