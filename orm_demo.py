from sqlalchemy import create_engine, text, MetaData, Table, Column, Integer, String, ForeignKey

engine = create_engine('mysql+pymysql://root:root@localhost:3306/db_test_orm')

metadata = MetaData()

tb_menu_type = Table(
    "tb_menu_type",
    metadata,
Column("id", Integer, primary_key=True, autoincrement=True),
    Column("type_name", String(100), nullable=False),
)

# 使用ORM对象，需要初始化一个metadata，然后嵌入到Table对象中
tb_menu = Table(
    'tb_menu',
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("menu_name", String(100), nullable=False),
    Column("menu_key", String(100), nullable=False),
    Column("menu_icon", String(100)),
    Column("menu_type", ForeignKey("tb_menu_type.id"), nullable=False), #使用ForeignKey来进行外键约束
)


if __name__ == '__main__':
    # 调用 MetaData对数据库进行Create或者Insert操作
    metadata.create_all(engine)
    print("Finish....")