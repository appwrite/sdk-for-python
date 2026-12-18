from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .sandbox_process import SandboxProcess


class SandboxProcessList(AppwriteModel):
    """
    Sandbox processes list

    Attributes
    ----------
    total : float
        Total number of processes that matched your query.
    processes : List[SandboxProcess]
        List of processes.
    """

    total: float = Field(..., alias='total')
    processes: List[SandboxProcess] = Field(..., alias='processes')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'total' not in data:
            data['total'] = 0
        if 'processes' not in data:
            data['processes'] = []
        return data
