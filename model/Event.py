from pydantic import BaseModel, Field
from typing import Union
from datetime import date, time
import uuid

class Event(BaseModel):
    # event_id: Union[str, None]
    event_type: str
    # event_name: Union[str, None]
    # event_date: date = Field(default_factory=date.today)
    # event_time: time = Field(default_factory=time)
    # event_message: Union[dict, None]