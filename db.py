from sqlalchemy import Boolean, Column, Integer, String, Date, create_engine
from sqlalchemy.ext.declarative import declarative_base

#こっちのファイルはテーブル定義書

SQLALCHEMY_DATABASE_URI = "sqlite:///./test.db" #接続先データベースURL

engine = create_engine(SQLALCHEMY_DATABASE_URI ,connect_args={"check_same_thread": False},echo=True) 
#第一引数は接続URL、第二引数は同じスレッドからのみ同じDB接続を許可するため、複数スレッドで動くFastAPI使用時はその縛りを外す必要がある、echoはログ出力、念の為付けておく
Base = declarative_base()#ベース作成

class Todo(Base):
    __tablename__ = "todos"
    id = Column('id',Integer, primary_key=True, index=True)
    title = Column('title',String, index=True)
    memo = Column('memo',String, nullable=True)
    deadline = Column('deadline',Date, nullable=True)
    color = Column('color',String, default="blue")
    priority = Column('priority',Integer, default=3)
    done = Column('done',Boolean, default=False)

Base.metadata.create_all(bind=engine)#DB作成
