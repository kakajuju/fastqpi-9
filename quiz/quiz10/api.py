
# uvicorn api:app --reload

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from book import book_router, OutOfstockError

app = FastAPI()

# app.include_router(book_router)

app.include_router(book_router, prefix="/api", tags=["도서"]
)


#문제3.
@app.exception_handler(OutOfstockError) #OutOfstockError 발생하면 이 함수를 실행
def out_of_stock_handler( request: Request, ex: OutOfstockError ):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"error": "OUT_OF_STOCK", "title": ex.book.title, "stock": ex.book.stock}
    )