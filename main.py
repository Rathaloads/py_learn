from ctypes import windll

from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

engine = create_engine('mysql+pymysql://root:root@localhost:3306/db_test_orm')

def run():
    with engine.connect() as conn:
        # 插入
        sql_insert = text("""
            INSERT INTO tb_player (tb_player.`name`, tb_player.phone, tb_player.`password`) VALUES (:name, :phone, :password);
        """)
        # conn.execute(sql_insert, [
        #     {"name": "Alex", "phone": "+9112345678", "password": "123456"},
        #     {"name": "Bob", "phone": "+9112345678", "password": "123456"},
        #     {"name": "Charlie", "phone": "+9112345678", "password": "123456"},
        # ])
        # conn.commit()

        #查询
        sql_search = text("""
            SELECT * FROM tb_player WHERE tb_player.`name` = :name;
        """)
        result = conn.execute(sql_search, {"name": "Bob"})
        print(result.all())

# 基于事务的提交数据
def run2():
    """
    使用事务提交，如果成功的话会自动调用COMMIT，如果失败则会RollBack
    :return:
    """
    with engine.begin() as conn:
        try:
            sql_insert = text("""
                              INSERT INTO tb_player (tb_player.`name`, tb_player.phone, tb_player.`password`) VALUES (:name, :phone, :password);
            """)
            conn.execute(sql_insert, [
                {
                    "name": "李春明",
                    "phone": "+91639013573",
                    "password": "448113"
                },
                {
                    "name": "王建国",
                    "phone": "+1992142948",
                    "password": "393524"
                },
                {
                    "name": "张伟",
                    "phone": "+44191153752",
                    "password": "711293"
                },
                {
                    "name": "刘洋",
                    "phone": "+61572869888",
                    "password": "621564"
                },
                {
                    "name": "陈磊",
                    "phone": "+81490814067",
                    "password": "377281"
                },
                {
                    "name": "杨芳",
                    "phone": "+82546283153",
                    "password": "690207"
                },
                {
                    "name": "赵强",
                    "phone": "+65909227564",
                    "password": "149863"
                },
                {
                    "name": "黄丽",
                    "phone": "+33818155740",
                    "password": "495773"
                },
                {
                    "name": "周勇",
                    "phone": "+49903570273",
                    "password": "557107"
                },
                {
                    "name": "吴霞",
                    "phone": "+852746991529",
                    "password": "144374"
                }

            ])
        except Exception as e:
            print(e)

# 查询返回的Result对象
def run3():
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT * FROM tb_player;
        """))
        for row in result:
            print(f"id={row.id}, name={row.name}, phone={row.phone}, password={row.password}")

        for dic_row in result.mappings():
            print(f"id={dic_row['id']}, name={dic_row['name']}")


# 基于ORM的返回
def orm_run1():
    sql_query = text("SELECT * FROM tb_player WHERE id>:num")
    with Session(engine) as session:
        result = session.execute(sql_query, {"num": 5})
        for row in result:
            print(f"id={row.id}, name={row.name}")







if __name__ == '__main__':
    orm_run1()