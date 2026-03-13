from sqlalchemy import create_engine, text, Column, Integer, String, select, Table, MetaData, func
from  sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session

engine = create_engine('mysql+pymysql://root:root@localhost:3306/db_test_orm')

#创建声明式的基类，声明式的基类里面包含了MetaData对象
class Base(DeclarativeBase):
    pass

class SysUser(Base):
    __tablename__ = 'sys_user'

    id: Mapped[int] = mapped_column('id', Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column('username', String(30), nullable=False)
    account: Mapped[str] = mapped_column('account', String(100), nullable=False)
    password: Mapped[str] = mapped_column('password', String(100), nullable=False)
    login_time: Mapped[int] = mapped_column('login_time', Integer)
    update_time: Mapped[int] = mapped_column('update_time', Integer)
    refresh_token: Mapped[str] = mapped_column('refresh_token', String(255))
    token: Mapped[str] = mapped_column('token', String(255))

    def __repr__(self):
        return f'SysUser(id={self.id}, username={self.username}, account={self.account}, login_time={self.login_time}, update_time={self.update_time}, refresh_token={self.refresh_token}, token={self.token})'


class SysRole(Base):
    __tablename__ = 'sys_role'
    id: Mapped[int] = mapped_column('id', Integer, primary_key=True, autoincrement=True)
    role_name: Mapped[str] = mapped_column('role_name', String(30), nullable=False)
    role_desc: Mapped[str] = mapped_column('role_desc', String(100))
    role_key: Mapped[str] = mapped_column('role_key', String(30), nullable=False)
    def __repr__(self):
        return f'SysRole(id={self.id}, role_name={self.role_name}, role_desc={self.role_desc}, role_key={self.role_key})'


print(Base.metadata)

if __name__ == '__main__':
    # 从 ORM 映射向数据库发出 DDL
    # Base.metadata.create_all(engine)
    print(select(SysRole))
    print(select(SysRole.role_name, SysRole.role_desc))
    tb_player = Table('tb_player', MetaData(), autoload_with=engine)
    with Session(engine) as session:
        row = session.execute(select(SysRole)).first()
        rows = session.execute(select(SysRole.role_name, SysRole.role_key, SysRole.id).order_by(SysRole.id)).all()
        print(row)
        print("---------------------------")
        print(rows)
        print("==============================")
        # 更复杂一点的查询
        row2 = session.execute(
            select(SysRole.role_name, SysRole.role_key, tb_player.c.name).where(
                SysRole.id == tb_player.c.id
            )
        ).all()
        print(row2)
        print("===================================")
        row3 = session.execute(
            select(tb_player.c.id, tb_player.c.name).order_by(tb_player.c.id.desc())
        ).all()
        row4 = session.execute(
            select(SysRole).order_by(SysRole.id.asc())
        ).all()
        print(row3)
        print(row4)
        print("------------------------------")
        r = session.execute(
            select(func.count()).select_from(SysRole)
        )
        print(r.scalar())