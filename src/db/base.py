from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import AsyncSession

class Database:
    def __init__(self, session_model=None):
        self.engine = create_engine('sqlite:///softwaresales.db')
        self.session = AsyncSession(engine=self.engine)
        self.session_model = session_model

    async def close(self):
        if self.session:
            await self.session.close()

    async def get_session(self):
        return self.session

    @property
    def engine(self):
        return self.engine