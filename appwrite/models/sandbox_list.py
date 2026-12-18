from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .sandbox import Sandbox


class SandboxList(AppwriteModel):
    """
    Sandboxes list

    Attributes
    ----------
    total : float
        Total number of sandboxes that matched your query.
    sandboxes : List[Sandbox]
        List of sandboxes.
    """

    total: float = Field(..., alias='total')
    sandboxes: List[Sandbox] = Field(..., alias='sandboxes')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'total' not in data:
            data['total'] = 0
        if 'sandboxes' not in data:
            data['sandboxes'] = []
        return data
