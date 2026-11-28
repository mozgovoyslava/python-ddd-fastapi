from pydantic import BaseModel, Field

from infra.repositories.filters.messages import GetMessagesInfraFilter


class GetMessagesFilter(BaseModel):
    limit: int = Field(default=10, ge=1)
    offset: int = Field(default=0, ge=0)

    def to_infra(self) -> GetMessagesInfraFilter:
        return GetMessagesInfraFilter(
            limit=self.limit,
            offset=self.offset,
        )
