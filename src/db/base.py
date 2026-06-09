from asyncpg import create_pool

class Database:
    def __init__(self, config):
        self.pool = create_pool(
            host=config['db_host'],
            port=config['db_port'],
            database=config['db_name'],
            user=config['db_user'],
            password=config['db_password'],
            min_size=5,
            max_size=10
        )

    def get_session(self):
        return self.pool.acquire()

    def close_session(self, session):
        self.pool.release(session)

    def close(self):
        self.pool.close()