# FastAPI 퀴즈7 - 도서 관리 API 만들기


todos 폴더와 같은 구조(api.py / book.py / model.py)로 도서 관리 API 를 만드세요.


실행 : `cd quiz/quiz07` → `uvicorn api:app --reload`


## 문제1) model.py
- `Book` : id(int), title(str), author(str), price(int, 0 이상), stock(int, 기본값 0)
- `BookUpdate` : title, author, price, stock (수정할 때 받을 값, 모두 필수)
- /docs 에 보일 예시 데이터를 model_config 로 넣으세요


## 문제2) book.py - APIRouter (book_router)
| 메서드 | 경로 | 기능 |
|---|---|---|
| POST | /books | 도서 추가 (같은 id 가 있으면 추가하지 않고 메시지) |
| GET | /books | 전체 조회. 쿼리 매개변수 author(생략 가능)가 있으면 저자가 같은 책만 |
| GET | /books/{book_id} | 단건 조회 |
| PUT | /books/{book_id} | 수정 |
| DELETE | /books/{book_id} | 삭제 |


## 문제3)
GET /books/search?keyword=파이썬 : 제목에 keyword 가 들어간 책 목록 (keyword 는 1글자 이상 필수)
※ /books/{book_id} 보다 먼저 등록해야 하는 이유를 주석으로 적으세요


## 문제4)
GET /books/stats : 전체 책 권수, 재고 합계, 평균 가격을 응답하세요.
`{"count": 3, "total_stock": 12, "avg_price": 27000.0}`  (책이 없으면 avg_price 는 0)


## 문제5)
api.py 에서 book_router 를 `prefix="/api"`, `tags=["도서"]` 로 등록하고 /docs 에서 경로가 어떻게 바뀌는지 확인하세요.

# FastAPI 퀴즈10 - 도서 관리 API 개선 (응답 모델 + 오류 처리)

퀴즈7 의 도서 관리 API(quiz/quiz07)를 복사해서 개선하세요.

실행 : `cd quiz/quiz10` → `uvicorn api:app --reload`

## 문제1) 상태 코드
- 도서 추가 성공 : 201
- 같은 id 추가 : 409 (`HTTPException`)
- 없는 id 조회/수정/삭제 : 404
- 삭제 성공 : 204 (바디 없음)

## 문제2) 응답 모델 (model.py)
- `BookOut` : id, title, author, price (재고 stock 은 응답에서 숨기기)
- `BookList` : books (BookOut 리스트)
- 전체 조회, 검색 → `BookList`, 단건 조회 → `BookOut`
- `BookStats` : count, total_stock, avg_price → 통계 응답 모델

## 문제3) 재고 차감
- POST /books/{book_id}/order?quantity=2 : 재고를 quantity 만큼 줄이세요
- 재고가 부족하면 사용자 정의 예외 `OutOfStockError` → 예외 처리기에서 409 와
`{"error": "OUT_OF_STOCK", "title": 책제목, "stock": 남은재고}` 응답
- 성공하면 `{"message": "주문 완료", "stock": 남은재고}`

## 문제4)
없는 책을 찾는 코드가 여러 번 반복됩니다. `find_book(book_id) -> Book` 함수를 만들어서
없으면 그 함수 안에서 404 를 raise 하게 바꾸세요.