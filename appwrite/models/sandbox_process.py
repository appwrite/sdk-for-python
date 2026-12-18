from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class SandboxProcess(AppwriteModel):
    """
    Sandbox process

    Attributes
    ----------
    id : str
        Process ID, unique within its sandbox.
    command : str
        Command the process runs. Empty for a terminal running an interactive shell.
    pty : bool
        Whether the process runs on a terminal.
    running : bool
        Whether the process is still running.
    exitcode : Optional[float]
        Exit code once the process has exited, 128 plus the signal number when a signal killed it. Null while it runs.
    cols : float
        Terminal width in columns. 0 without a terminal.
    rows : float
        Terminal height in rows. 0 without a terminal.
    startedat : str
        Process start date in ISO 8601 format.
    endedat : Optional[str]
        Process exit date in ISO 8601 format. Null while it runs.
    """

    id: str = Field(..., alias='$id')
    command: str = Field(..., alias='command')
    pty: bool = Field(..., alias='pty')
    running: bool = Field(..., alias='running')
    exitcode: Optional[float] = Field(default=None, alias='exitCode')
    cols: float = Field(..., alias='cols')
    rows: float = Field(..., alias='rows')
    startedat: str = Field(..., alias='startedAt')
    endedat: Optional[str] = Field(default=None, alias='endedAt')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if '$id' not in data and 'id' not in data:
            data['$id'] = ''
        if 'command' not in data:
            data['command'] = ''
        if 'pty' not in data:
            data['pty'] = False
        if 'running' not in data:
            data['running'] = False
        if 'cols' not in data:
            data['cols'] = 0
        if 'rows' not in data:
            data['rows'] = 0
        if 'startedAt' not in data and 'startedat' not in data:
            data['startedAt'] = ''
        return data
