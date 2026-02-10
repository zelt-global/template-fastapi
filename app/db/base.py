from sqlalchemy import MetaData
from sqlalchemy.orm import declarative_base
import settings

Base = declarative_base(metadata=MetaData(schema=settings.SERVICE_NAME))