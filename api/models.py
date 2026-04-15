from typing import Any, Dict, List, Optional

from pydantic import BaseModel


class FileRecord(BaseModel):
    professor: Optional[str] = None
    subject: Optional[str] = None
    link: Optional[str] = None
    extra: Dict[str, Any] = {}

    @classmethod
    def from_row(cls, row: Dict[str, Any]) -> "FileRecord":
        known = {"professor", "subject", "link"}
        extra = {key: value for key, value in row.items() if key not in known}
        return cls(
            professor=row.get("professor"),
            subject=row.get("subject"),
            link=row.get("link"),
            extra=extra,
        )


class FileListResponse(BaseModel):
    data: List[FileRecord]
    limit: int
    offset: int


class SearchResponse(BaseModel):
    data: List[FileRecord]

