from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class SandboxFile(AppwriteModel):
    """
    Sandbox file

    Attributes
    ----------
    name : str
        File or directory name.
    type : str
        Entry type. Possible values: file, directory.
    size : float
        File size in bytes.
    """

    name: str = Field(..., alias='name')
    type: str = Field(..., alias='type')
    size: float = Field(..., alias='size')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'name' not in data:
            data['name'] = ''
        if 'type' not in data:
            data['type'] = 'file'
        if 'size' not in data:
            data['size'] = 0
        return data
