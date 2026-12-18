from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .sandbox_file import SandboxFile


class SandboxFileList(AppwriteModel):
    """
    Sandbox files list

    Attributes
    ----------
    total : float
        Total number of files that matched your query.
    files : List[SandboxFile]
        List of files.
    """

    total: float = Field(..., alias='total')
    files: List[SandboxFile] = Field(..., alias='files')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'total' not in data:
            data['total'] = 0
        if 'files' not in data:
            data['files'] = []
        return data
