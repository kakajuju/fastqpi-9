from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def welcome()  -> dict :
    return {"message": "퀴즈1 API 입니다"}


@app.get("/me")
def me():
    return {"name": "홍길동", "age": 25, "hobby": ["축구", "게임"]}


menu_coffe = [
    {"name": "아메리카노", "price": 4500},
    {"name": "라떼", "price": 5000}, 
    {"name": "녹차", "price": 4800}
]

@app.get("/menu")
def menu() -> dict:
    return {"menu":menu_coffe}


result = []

for p in menu_coffe:
    if p['price'] < 5000:
        result.append(p['name'])

print(result)

@app.get("/menu/cheap")
def cheap() -> dict:
    return {"menu":result}


from datetime import datetime

now = datetime.now()
print(now.year, now.month, now.day)

@app.get("/today")
def today() -> dict:
    return {"date":  f"{now.year}-{now.month}-{now.day}", "weekday": "화"}

# 문제6)
# 404 Not Found로 실행 실패했어요