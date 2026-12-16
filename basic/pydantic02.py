# pydantic 중첩, Field 검증

from pydantic import BaseModel, ValidationError, Field, EmailStr, field_validator
from typing import Optional

# 1. 중첩 모델 : 모델안에 다른 모델
class Item(BaseModel):
    item: str
    status:str

class Todo(BaseModel):
    id: int
    item: Item #클래스 Item 타입 모델

todo1 = Todo(id=1, item={'item':'중첩아이템1','status':'완료'})
print(todo1)
print(todo1.item.status)
print(todo1.item.item)
print(todo1.model_dump())
print(todo1.model_dump_json())

try:
    Todo(id=2, item={'item':'중첩아이템2'})
except ValidationError as e:
    print(e.errors()[0]['loc'])
    print(e.errors()[0]['type'])
    print(e.errors()[0]['msg'])

# 2. 리스트 안의 모델
class Address(BaseModel):
    city: str
    zipcode: str

class Member(BaseModel):
    name: str
    addresses: list[Address] = []

m1 = Member(name='가나다', addresses=[{'city':'서울','zipcode':'12345'},
                                    {'city':'대전','zipcode':'56788'}  ])

print(m1)
print(m1.addresses[0].city)
print(m1.addresses[1].zipcode)


# 3. 필드 검증
# Field : 기본값 + 검증조건 + 문서설명
# gt|ge|lt|le=숫자 (초과|이상|미만|이하), min_length|max_length 길이
# >  >=  <  <=
# gt = greater than
# ge = grater than equal

class Product(BaseModel):
    name:str = Field(min_length=1, max_length=10, description="상품 이름 항목")
    price:int = Field(gt=0, description="가격 (0보다 큼)")
    stock:int = Field(default=0, ge=0, description="0이상. 기본값 0 재고")  # 기본값
    tags: list[str] = Field(default_factory=list)   #기본값을 만들어주는 함수

p1 = Product(name="물티슈", price=500)
print(p1)

try:
    p2 = Product(name="", price=-2000)
except ValidationError as e:
    print("검증실패 : ", e.error_count(), '개')
    for err in e.errors():
        print(' ', err['loc'], err['type'], err['msg'])

# 4. EmailStr : 이메일 형식 검사
class SignUp(BaseModel):
    email: EmailStr
    password: str = Field(min_length=4)
    # nickname: Optional[str] = None
    nickname: str | None = None

print( SignUp(email='abc@abxc.com', password='1234') )

try:
    print( SignUp(email='abcdv.com', password='123') )
except ValidationError as e:
    print("검증실패 : ", e.error_count(), '개')
    for err in e.errors():
        print(' ', err['loc'], err['type'], err['msg'])

# 5. field_validator    직접 검증 규칙 만들기

class Score(BaseModel):
    name: str
    score: int

    @field_validator('score')
    @classmethod
    def check_score(cls, value:int) -> int:
        if not (0<= value <= 100):
            raise ValueError('점수는 0~100사이')
        return value

    @field_validator('name')
    @classmethod
    def strip_name(cls, value:str) -> str:
        return value.strip()        #요청으로 들어온 값에 대해 검증하면서 공백제거하면서 반환

print( Score(name='이름이름', score=90) )
print( Score(name=' 이름이름 ', score=92) )
# print( Score(name=' 이름이름 ', score=150) )


# 6. 모델 상속
class TodoBase(BaseModel):  # item
    item: str

class TodoCreate(TodoBase): # item
    pass

class TodoOut(TodoBase):     # item id
    id: int

print( TodoOut(id=1, item='abc') )
