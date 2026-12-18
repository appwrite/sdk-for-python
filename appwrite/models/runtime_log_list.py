from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .runtime_log import RuntimeLog


class RuntimeLogList(AppwriteModel):
    """
    Runtime log list

    Attributes
    ----------
    total : float
        Total number of logs that matched your query.
    logs : List[RuntimeLog]
        List of logs.
    """

    total: float = Field(..., alias='total')
    logs: List[RuntimeLog] = Field(..., alias='logs')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'total' not in data:
            data['total'] = 0
        if 'logs' not in data:
            data['logs'] = []
        return data
