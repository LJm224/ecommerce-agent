"""Shared read-only tool contracts. Identity is execution context, never model input."""
from pydantic import BaseModel, ConfigDict, Field, StringConstraints
from typing import Annotated

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=1000)]


class Payload(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Search(Payload):
    query: Text
    product: str | None = None
    category: str | None = None
    limit: int = Field(default=5, ge=1, le=10)


class Hit(Payload):
    source: str
    version: int
    snippet: str
    score: float


class Evidence(Payload):
    hits: list[Hit]


ORDER_PATTERN = r"^DEMO-[0-9]{4}$"


class OrderKey(Payload):
    order_id: str = Field(pattern=ORDER_PATTERN)


class OrderInfo(Payload):
    order_id: str
    product: str
    status: str
    paid_fen: int = Field(ge=0)


class Logistics(Payload):
    order_id: str
    progress: str


class NotFound(Exception):
    """Missing and unauthorized orders intentionally look identical."""
