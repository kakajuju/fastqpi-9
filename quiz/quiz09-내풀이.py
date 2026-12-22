'''
[FastAPI 퀴즈9 - 오류 처리]


실행 : uvicorn quiz.quiz09:app --reload


간단한 은행 계좌 API 를 만듭니다. accounts 딕셔너리를 사용하세요.


문제1)
GET /accounts/{owner} : 잔액을 응답하세요. {"owner": "hong", "balance": 10000}
없는 계좌면 HTTPException 으로 404, detail "계좌가 없습니다"


문제2)
POST /accounts : 바디 {"owner": "lee", "balance": 0} 로 계좌를 만드세요. 성공하면 201.
이미 있는 owner 면 409, detail "이미 있는 계좌입니다"


문제3)
POST /accounts/{owner}/withdraw?amount=5000 : 출금하세요.
  - amount 가 0 이하이면 400, detail "출금액은 0보다 커야 합니다"
  - 잔액보다 많으면 사용자 정의 예외 InsufficientBalanceError 를 raise 하고,
    예외 처리기에서 400 상태 코드와
    {"error": "INSUFFICIENT_BALANCE", "balance": 현재잔액, "requested": 요청금액} 으로 응답하세요.


문제4)
POST /transfer : 바디 {"sender": "hong", "receiver": "kim", "amount": 3000} 로 이체하세요.
보내는 사람/받는 사람이 없으면 404, 잔액이 부족하면 문제3 의 예외를 그대로 사용하세요.
(출금 로직을 함수 withdraw(owner, amount) 로 만들어 문제3, 4 에서 같이 쓰세요)
'''
from fastapi import FastAPI, HTTPException, status, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from pydantic import BaseModel

app = FastAPI()

accounts = {
    "hong": 10000
    }

# 문제1)
# GET /accounts/{owner} : 잔액을 응답하세요. {"owner": "hong", "balance": 10000}
# 없는 계좌면 HTTPException 으로 404, detail "계좌가 없습니다"

@app.get("/accounts/{owner}")
def get_accounts(owner:str) -> dict:
    if owner not in accounts:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="계좌가 없습니다"
        )
    return {"owner": owner, "balance": accounts[owner]}


# 문제2)
# POST /accounts : 바디 {"owner": "lee", "balance": 0} 로 계좌를 만드세요. 성공하면 201.
# 이미 있는 owner 면 409, detail "이미 있는 계좌입니다"

class Account(BaseModel):
    owner: str
    balance: int

@app.post("/accounts")
def add_account(account:Account):
    if account.owner in accounts:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="이미 있는 계좌입니다"
        )

    return {"owner": owner, "balance": accounts[owner]}


# 문제3)
# POST /accounts/{owner}/withdraw?amount=5000 : 출금하세요.
#   - amount 가 0 이하이면 400, detail "출금액은 0보다 커야 합니다"
#   - 잔액보다 많으면 사용자 정의 예외 InsufficientBalanceError 를 raise 하고,
#     예외 처리기에서 400 상태 코드와
#     {"error": "INSUFFICIENT_BALANCE", "balance": 현재잔액, "requested": 요청금액} 으로 응답하세요.

class InsufficientBalanceError(Exception):       # 기존 Exception 상속
    def __init__(self, balance:int, requested:int ):
        self.balance = balance
        self.requested = requested

@app.exception_handler(InsufficientBalanceError)
def out_of_balance_handler( request: Request, ex: InsufficientBalanceError ):
    return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"error":"OUT_OF_balance",
                    "balance":ex.balance,
                    "requested": ex.requested}
        )


# 문제4)
# POST /transfer : 바디 {"sender": "hong", "receiver": "kim", "amount": 3000} 로 이체하세요.
# 보내는 사람/받는 사람이 없으면 404, 잔액이 부족하면 문제3 의 예외를 그대로 사용하세요.
# (출금 로직을 함수 withdraw(owner, amount) 로 만들어 문제3, 4 에서 같이 쓰세요)

class InsufficientBalanceError(Exception):       # 기존 Exception 상속
    def __init__(self, balance:int, requested:int ):
        self.balance = balance
        self.requested = requested