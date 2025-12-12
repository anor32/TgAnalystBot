from pprint import pprint

from sqlalchemy import Select, Connection, text
from sqlalchemy.orm import Session, relationship

from backend.config import engine
from json import load

from backend.models import Video, Base, VideoSnapshot


class BaseService:
    model = None  # abstract field


    def create_all(self,list_data: list[Base]):
        with Session(bind=engine) as session:
            instances = list_data
            session.add_all(instances)
            session.commit()
            for inst in instances:
                session.refresh(inst)
        return instances


class DBController(BaseService):
    model = Video
    def separate_relation(self,obj:dict,model_two):
        relation_models = []
        for key,val in obj.items():
            if isinstance(val,list):
                for rel_model in val:
                    model = model_two(**rel_model)
                    relation_models.append(model)
                    obj[key] = relation_models
        new_model = self.model(**obj)
        return new_model


    def load_from_json(self,json_path):
        with open(json_path, 'r') as f:
            videos = load(f)['videos']
            models_to_base =[]
            for video in videos:
                models_to_base.append(self.separate_relation(video, VideoSnapshot))
            super().create_all(models_to_base)
    @staticmethod
    def send_raw_sql_query(raw_query):
        with engine.connect()  as conn:
            query = text(raw_query)
            result = conn.execute(query)
            answer = result.scalar()
        return answer



if __name__ == '__main__':
    dbc = DBController()


