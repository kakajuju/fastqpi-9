## 문제2) book.py - APIRouter (book_router)
# 메서드	경로	기능
# POST	/books	도서 추가 (같은 id 가 있으면 추가하지 않고 메시지)
# GET	/books	전체 조회. 쿼리 매개변수 author(생략 가능)가 있으면 저자가 같은 책만
# GET	/books/{book_id}	단건 조회
# PUT	/books/{book_id}	수정
# DELETE	/books/{book_id}	삭제

from fastapi import APIRouter, Query, status, HTTPException, Response
from model import Book, BookUpdate, BookOut, BookList, BookStats 
from typing import Annotated

# 실행 : cd quiz/quiz07 → uvicorn api:app --reload

book_router= APIRouter()

book_list: list[Book] = [
    Book(id=1, title="title1", author="author1", price=12000, stock=0),
    Book(id=2, title="title2", author="author2", price=13000, stock=1),
    Book(id=3, title="title3", author="author3", price=14000, stock=2)
]


# POST	/books	도서 추가 (같은 id 가 있으면 추가하지 않고 메시지)
@book_router.post("/books",status_code=status.HTTP_201_CREATED) #문제1.
def add_book(book: Book) -> dict:
    for item in book_list:
        if item.id == book.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="ID 중복 저장 불가") #문제1.
    book_list.append(book)
    return {"message":"book 저장 성공"}


# GET	/books	전체 조회. 쿼리 매개변수 author(생략 가능)가 있으면 저자가 같은 책만
@book_router.get("/books", response_model=BookList) #문제2.
def retrieve_books(author: str | None = None) -> dict:
    if author is None:
        return {"books": book_list}

    result = [book for book in book_list if book.author == author]
    return {"books": result}


@book_router.get("/books/search", response_model=BookList) #문제2.
def search_books(keyword:Annotated[str, Query(min_length=1)] ):
    result = [book for book in book_list if keyword in book.title]
    # return {"book": result, "keyword":keyword}
    return {"book": result}


@book_router.get("/books/stats")
def books_stats() -> dict:
    count = len(book_list)  # 책 권 수
    total_stock = sum(book.stock for book in book_list)
    avg_price = sum(book.price for book in book_list) / count if count else 0
    return {"count": count, "total_stock": total_stock, "avg_price": avg_price}


# GET	/books/{book_id}	단건 조회
@book_router.get("/books/{book_id}", response_model=BookOut) #문제2.
def retrieve_book(book_id: int) -> dict:

    book = find_book(book_id)

    # for item in book_list:
    #     if item.id == book_id:
    #         return item #문제2.

    # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="책이 없습니다") #문제1.


# PUT	/books/{book_id}	수정
@book_router.put("/books/{book_id}")
def update_book(book_id:int, book_update:BookUpdate) -> dict:

    book = find_book(book_id)   #못찾으면 내부에서 알아서 raise 404
    # item 수정하는 대상
    item.title = book_update.title
    item.author = book_update.author
    item.price = book_update.price
    item.stock = book_update.stock
    return {"message":"수정 완료"}



    # for item in book_list:
    #     if item.id == book_id:
    #         #item 수정하는 대상
    #         item.title = book_update.title
    #         item.author = book_update.author
    #         item.price = book_update.price
    #         item.stock = book_update.stock
    #         return {"message":"수정 완료"}
    # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="해당 책이 없습니다") #문제1.

# 삭제
@book_router.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT) # 문제1.
def delete_book(book_id:int):

    book = find_book(book_id)
    book.list = 



    # for book in book_list:
    #     if book.id == book_id:
    #         book_list.remove(book)

    # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="해당 책이 없습니다") #문제1.


@book_router.get("/books/stats", response_model=BookStats)
def books_stats() -> dict:
    count = len(book_list)  #책 권수
    if book_list:
        total_stock = sum(book.stock for book in book_list)     #stock 합계(sum)
    else:
        total_stock = 0
        
    # 전체 책 가격 / 책의 권수
    if count == 0:
        avg_price = 0
    else:
        avg_price = sum(book.price for book in book_list) / count
        
    return {"count":count, "total_stock":total_stock, "avg_price":avg_price}



# ## 문제3) 재고 차감
# - POST /books/{book_id}/order?quantity=2 : 재고를 quantity 만큼 줄이세요
# - 재고가 부족하면 사용자 정의 예외 `OutOfStockError` → 예외 처리기에서 409 와
# `{"error": "OUT_OF_STOCK", "title": 책제목, "stock": 남은재고}` 응답
# - 성공하면 `{"message": "주문 완료", "stock": 남은재고}`
class OutOfstockError(Exception):       # 기존 Exception 상속
    # def __init__(self, title:str, stock:int):
    #     self.title = title
    #     self.stock = stock
    def __init__(self, book:Book):
        self.book = book

@book_router.post("/books/{book_id}/order")
def order_book(book_id: int, quantity:int = 1):
    for book in book_list:
            if book.id == book_id: # 아이디 중복
                if book.stock < quantity:
                    raise OutOfstockError(book)

                # 재고 충분
                # 재고 차감
                book.stock -= quantity
                return {"message": "주문 완료", "stock": book.stock}

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="해당 책이 없습니다") #문제1.

## 문제4)
# 없는 책을 찾는 코드가 여러 번 반복됩니다. `find_book(book_id) -> Book` 함수를 만들어서
# 없으면 그 함수 안에서 404 를 raise 하게 바꾸세요.

def find_book(book_id:int) -> Book:
    #책 찾기
    for book in book_list:
            if item.id == book_id:
                return book
    #못찾으면
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="해당 책이 없습니다") #문제1.


