# 表反射
from sqlalchemy import create_engine, text, Column, Integer, String, MetaData, Table, insert, select
from  sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

engine = create_engine('mysql+pymysql://root:root@localhost:3306/db_test_orm')
metadata = MetaData()

# 表反射+构建SQL表达式
def demo1():
    sys_role = Table('sys_role', metadata, autoload_with=engine)
    stm = insert(sys_role).values(role_name='developer', role_desc='开发人员', role_key='DEVELOPER')
    print(stm)
    # print(stm.compile())
    # 执行SQL语句
    with engine.connect() as conn:
        result = conn.execute(stm)
        conn.commit()
        print(result.inserted_primary_key)


def demo2():
    """
    多行插入
    :return:
    """
    sys_role = Table('sys_role', metadata, autoload_with=engine)
    # print(stm.compile())
    # 执行SQL语句
    with engine.connect() as conn:
        result = conn.execute(insert(sys_role),[
            {'role_name': 'test', 'role_desc': '测试人员', 'role_key': 'TEST'},
            {'role_name': 'test_manager', 'role_desc': '测试组长', 'role_key': 'TEST_MANAGER'},
            {'role_name': 'developer', 'role_desc': '开发人员', 'role_key': 'DEVELOPER'},
            {'role_name': 'developer_manager', 'role_desc': '开发组长', 'role_key': 'DEVELOPER_MANAGER'},
        ])
        conn.commit()
        print(result.inserted_primary_key_rows)

def demo3():
    """
    查询
    :return:
    """
    sys_role = Table('sys_role', metadata, autoload_with=engine)
    with engine.connect() as conn:
        result = conn.execute(
            select(sys_role.c.id, sys_role.c.role_name, sys_role.c.role_desc)
            .where(sys_role.c.role_name == 'test')
        )
        print(result.all())

def demo4():
    """
    查询打印语句
    :return:
    """
    sys_role = Table('sys_role', metadata, autoload_with=engine)
    print(select(sys_role).compile(engine))

    print(insert(sys_role).returning(sys_role.c.id, sys_role.c.role_name))

if __name__ == '__main__':
    demo4()