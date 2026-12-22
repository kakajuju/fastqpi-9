
from fastapi import FastAPI, HTTPException, status, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from pydantic import BaseModel

app = FastAPI()

stock = {"apple":3, "banana":0}


# 1. HTTPException 세팅     + header 세팅 가능
@app.get("/fruits/{name}")
def get_fruit(name:str) -> dict:
    if name not in stock:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="없는 상품입니다.",
            headers={"X-Error":"fruit not found"}
        )
    return {"name":name, "stock":stock[name]}

# 2. 사용자 정의 예외 클래스
class OutOfstockError(Exception):       # 기존 Exception 상속
    def __init__(self, name:str):
        self.name = name

# 3. 예외 처리기 등록 : 특징 Error(Exception) 이 발생하면 예외처리를 담당해라.
@app.exception_handler(OutOfstockError) #OutOfstockError 발생하면 이 함수를 실행
def out_of_stock_handler( request: Request, ex: OutOfstockError ):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"error":"OUT_OF_STOCK","message":ex.name + "재고가 없음"
                    , "path":request.url.path}
    )

@app.get("/bugtest")
def bugtest(name : str) -> int:
    if stock.get(name, 0) <= 0:
        raise OutOfstockError(name)
    return stock[name]


@app.post("/fruis/{name}/buy")
def buy_fruit(name:str) -> dict:
    # 과일 구매
    # 구매 후 남은 잔여재고 응답
    left = buy(name)

    # try:
    #     left = buy(name)
    # except: 
    #     pass

    return {"message":name + "구매완료", "left":left}



#일반함수
def buy(name : str) -> int:
    if stock.get(name, 0) <= 0:
        raise OutOfstockError(name) #못찾으면 or 재고가 없으면 raise

    stock[name] = stock[name] - 1   # 구매했다는 가정. 재고 -1
    return stock[name]  # 남은 재고 return


# 4. 요청  -> Mosel 제약 -> 검증
# 4229검증오륨)     RequestValidationError

class Order(BaseModel):
    name:str
    quantity: int

@app.post("/orders")
def create_order(order:Order):
    return {"order":order}

@app.exception_handler(RequestValidationError)
def request_validation_handler(request:Request, ex:RequestValidationError):
    errors = []
    for err in ex.errors():
        errors.append({"field": ".".join(str(x) for x in err["loc"]), "message":err["msg"]})

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={"message":"잘못된 요청입니다. 요청 값을 확인하세요", "errors":errors}
    )

# 5. 500 Internal Server Error
@app.get("/bug")
def bug():
    return 1 / 0

# @app.exception_handler(Exception)
# @app.exception_handler(ZeroDivisionError)
