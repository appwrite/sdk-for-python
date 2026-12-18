from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class SandboxExecution(AppwriteModel):
    """
    Sandbox execution

    Attributes
    ----------
    exitcode : float
        Exit code of the command. 124 when the timeout killed it.
    stdout : str
        Standard output of the command, up to 1 MiB.
    stderr : str
        Standard error of the command, up to 1 MiB.
    truncated : bool
        Whether stdout or stderr went past 1 MiB and was cut. Write large output to a file, or run the command as a process and read its output.
    duration : float
        How long the command ran, in seconds.
    """

    exitcode: float = Field(..., alias='exitCode')
    stdout: str = Field(..., alias='stdout')
    stderr: str = Field(..., alias='stderr')
    truncated: bool = Field(..., alias='truncated')
    duration: float = Field(..., alias='duration')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'exitCode' not in data and 'exitcode' not in data:
            data['exitCode'] = 0
        if 'stdout' not in data:
            data['stdout'] = ''
        if 'stderr' not in data:
            data['stderr'] = ''
        if 'truncated' not in data:
            data['truncated'] = False
        if 'duration' not in data:
            data['duration'] = 0
        return data
