
# [FastAPI 퀴즈4 - 경로/쿼리 매개변수]


# 실행 : uvicorn quiz.quiz04:app --reload


# 아래 students 리스트를 사용합니다.

from enum import Enum
from typing import Annotated, Optional


from fastapi import FastAPI, Path, Query


app = FastAPI()


students = [
    {"id": 1, "name": "김민수", "grade": 1, "score": 88},
    {"id": 2, "name": "이영희", "grade": 2, "score": 95},
    {"id": 3, "name": "박철수", "grade": 2, "score": 72},
    {"id": 4, "name": "김민지", "grade": 3, "score": 91},
    {"id": 5, "name": "최지훈", "grade": 1, "score": 65},
]




# 문제1)
# GET /students  : 전체 학생 목록을 응답하세요.
# 쿼리 매개변수 grade(학년, 생략 가능)가 있으면 그 학년 학생만 응답하세요.
#   /students?grade=2


@app.get("/students")
def grade(grade:int)-> dict:
    result = [ todo for todo in students if grade == todo["grade"]]
    return {"students":result}


# 문제2)
# GET /students/{student_id}  : 번호가 같은 학생 한 명을 응답하세요.
# 없으면 {"message": "학생이 없습니다"} 를 응답하세요.
# student_id 는 1 이상만 허용하세요. (Path 검증)

@app.get("/students/{student_id}")
def get_student(student_id: Annotated [int, detail:bool = False, Path(title="번호", description="1 이상만 허용", ge=1)]) -> dict:
    for todo in students:
        if todo["id"] == student_id:

            if detail:
                return {"student": todo}
            
            return{"student_id":todo["id"]}

    return {"message":"학생이 없습니다."}




# 문제3)
# GET /students/search/name  : 쿼리 매개변수 keyword(2글자 이상, 필수)가
# 이름에 들어있는 학생 목록을 응답하세요.
#   /students/search/name?keyword=김민
\
@app.get("/students/search/name")
def search(
    name: Annotated[str, Query(min_length=2, description="학생 이름")]
    ) -> dict:
    result2 = [ todo for todo in students if name in todo["name"]]
        return {"students":result2}


# 문제4)
# GET /students/top/{count}  : 점수가 높은 순서로 count 명을 응답하세요.
# 쿼리 매개변수 reverse=true 를 주면 점수가 낮은 순서로 응답하세요.
#   /students/top/3   /students/top/2?reverse=true
# @app.get("/students/top/{count}")
# def count(count:int, reverse=true) -> dict:







# 문제5)
# GET /calc/{op}  : op 는 add, sub, mul, div 중 하나(Enum)이고,
# 쿼리 매개변수 a, b(실수)를 계산한 결과를 응답하세요.
#   /calc/add?a=3&b=5  → {"op": "add", "a": 3.0, "b": 5.0, "result": 8.0}
# div 에서 b 가 0 이면 {"message": "0으로 나눌 수 없습니다"}





class Calc(str, Enum):
    add = "add"
    sub = "sub"
    mul = "mul"
    div = "div"

@app.get("/calc/{op}")
def get_calc(op:Calc, a: int, b: int) -> dict:    # (book food toy 만 가능)
    if calc == Calc.add:
        return {"category":category, "message": "도서코너"}

    return {"category":category, "message": "그 외 코너"}
