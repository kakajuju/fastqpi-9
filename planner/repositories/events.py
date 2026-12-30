
import json
from sqlmodel import Session, text
from models.events import Event, EventCreate

EVENT_COLUMNS = " id, title, image, description, tags, location "

# 수정할수 있는 컬럼
UPDATABLE_COLUMNS = ("title", "image", "description", "tags", "location")

# list[str] -> json 포맷으로 변환하는 함수
def to_json(tags: list[str]) -> str:
    return json.dumps(tags, ensure_ascii=False)    #한글사용을 위해

# event 전체 조회
def get_events(session:Session) -> list[Event]:
    rows = session.exec(text(f"SELECT {EVENT_COLUMNS} FROM event ORDER BY id ")).mappings().all()
    result = [Event.model_validate(row) for row in rows]
    return result

# event 단건 조회 key값 기준
def get_event(session:Session, event_id:int) -> Event | None:
    row = session.exec(text(f"SELECT {EVENT_COLUMNS} FROM event WHERE id = :event_id "),
                        params={"event_id":event_id}).mappings().all()

    result = [Event.model_validate(row) if row else None]

    return result

# event 생성

def create_event(session:Session, item:EventCreate) -> Event:
    row = session.exec(text(f'''
                        INSERT INTO event (title, image, description, tags, location)
                        VALUES (:title, :image, :description, :tags, :location)
                        RETURNING {EVENT_COLUMNS}
                    '''),
                    params={ **item.model_dump(), "tags":to_json(item.tags) }).mappings().first()
                                                # 앞에있는 tags key값을 덮어쓰기
                                                # item.tags 를 json 포맷으로 변환해서 주입
    session.commit()

    result = Event.model_validate(row)
    return result

    # 모델객체 -> dict -> **dict

#단건 삭제
def delete_event(session:Session, event_id:int) -> bool:
    rowcount = session.exec(text("DELETE FROM event WHERE id = :event_id"), params={"event_id":event_id}).rowcount
    session.commit()
    return rowcount == 1


#전체 삭제
def delete_all_event(session:Session) -> int:
    rowcount = session.exec(text("DELETE FROM event")).rowcount
    session.commit()
    return rowcount

#이벤트 수정
def update_event(session:Session, event_id:int, data:dict) -> Event | None:
    # params = {column: data[column] for column in UPDATABLE_COLUMNS}
    params = {column: data.get(column) for column in UPDATABLE_COLUMNS}



    if params["tags"] is not None:
        params["tags"] = to_json(params["tags"])

    row = session.exec(text(f'''
                UPDATE event
                SET
                    title = COALESCE(:title, title),
                    image = COALESCE(:image, image),
                    description = COALESCE(:description, description),
                    tags = COALESCE(:tags, tags),
                    location = COALESCE(:location, location)
                WHERE
                    id = :event_id
                RETURNING {EVENT_COLUMNS}
                '''), params={**params, "event_id":event_id}).mappings().first()
    session.commit()

    if row is None:
        return None

    event = Event.model_validate(row)
    return event
