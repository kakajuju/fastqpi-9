
"""
GET /event/         전체조회
GET /event/{id}     단건조회
POST /event/new     생성
DELETE /event/{id}  단건삭제
DELETE /event/      전체삭제
"""

# uvicorn main:app --reload

from fastapi import APIRouter, HTTPException, status, Depends
from models.events import Event, EventCreate, EventUpdate
from sqlmodel import Session
from database.connection import get_session
from repositories import events as event_repository
from typing import Annotated

event_router = APIRouter()

# events: list[Event] = []

SessionDep = Annotated[Session, Depends(get_session)]

# response_model 지정
# -> 응답 타입 list[Evnet] 모델로 응답시 fastapui 가 json 포맷 변환해서 반환
@event_router.get("/")
# def get_all_events(session: Annotated[Session, Depends(get_session)]) -> list[Event]:
def get_all_events(session: SessionDep) -> list[Event]:
    #result = event_repository.get_events(session)
    #return result
    return event_repository.get_events(session)


# prefix="/event"
@event_router.get("/{id}")
def get_event(id:int, session: SessionDep) -> Event:

    event = event_repository.get_event(session, id)
    if event is not None:   # None이 아니면
        return event
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="이벤트가 존재하지 않습니다.")

@event_router.post("/new", status_code=status.HTTP_201_CREATED)
def create_event(event: EventCreate, session: SessionDep) -> dict:
    new_event = event_repository.create_event(session, event)
    return {"message":"이벤트 등록 성공", "new_event_id":new_event.id}


@event_router.delete("/{id}")
def delete_event(id:int, session: SessionDep) -> dict:

    result = event_repository.delete_event(session, id)
    if result:
            return {"message":"이벤트 등록 성공"}

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="이벤트가 존재하지 않습니다.") 

@event_router.delete("/")
def delete_all_events(session: SessionDep) -> dict:
    rowcount = event_repository.delete_all_event(session)
    return {"message":"이벤트 전체 삭제 성공", "삭제된 개수":rowcount}

@event_router.put("/{id}")
def update_event(id: int, body: EventUpdate, session: SessionDep) -> Event:

    event_data = body.model_dump(exclude_unset=True)
    event = event_repository.update_event(session, id, event_data)

    if event is not
            return event # 수정이 반영된 event

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="이벤트가 존재하지 않습니다.") 
