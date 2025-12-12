from pprint import pprint

from sqlalchemy import Select
from sqlalchemy.orm import Session

from backend.config import engine
from json import load

from backend.models import Video


class BaseService:
    model = None  # abstract field


    def create_all(self,list_data:list[dict]|dict):
        if  isinstance(list_data, dict):
            list_data =  list(list_data)

        with Session(bind=engine) as session:
            instances = [self.model(**data) for data in list_data]
            session.add_all(instances)
            session.commit()
            for inst in instances:
                session.refresh(inst)
        return instances


class DBController(BaseService):
    model = Video
    def load_from_json(self,json_path):
        with open(json_path, 'r') as f:
            videos = load(f)
            super().create_all(videos['videos'])




if __name__ == '__main__':
    dbc = DBController()
    dbc.load_from_json('../videos.json')

