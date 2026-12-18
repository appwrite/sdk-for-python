from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class SandboxProcessOutput(AppwriteModel):
    """
    Sandbox process output

    Attributes
    ----------
    data : str
        Output written since `offset`, stdout and stderr in the order written. For a terminal, the raw screen output including escape sequences.
    offset : float
        Byte offset `data` starts at. Later than the offset asked for when that output is no longer kept: a sandbox keeps the last 1 MiB of each process&#039;s output.
    nextoffset : float
        Byte offset to read from next.
    running : bool
        Whether the process is still running. Once false and `data` is empty, all output has been read.
    exitcode : Optional[float]
        Exit code once the process has exited. Null while it runs.
    """

    data: str = Field(..., alias='data')
    offset: float = Field(..., alias='offset')
    nextoffset: float = Field(..., alias='nextOffset')
    running: bool = Field(..., alias='running')
    exitcode: Optional[float] = Field(default=None, alias='exitCode')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'data' not in data:
            data['data'] = ''
        if 'offset' not in data:
            data['offset'] = 0
        if 'nextOffset' not in data and 'nextoffset' not in data:
            data['nextOffset'] = 0
        if 'running' not in data:
            data['running'] = False
        return data
