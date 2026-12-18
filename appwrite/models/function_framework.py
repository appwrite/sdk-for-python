from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class FunctionFramework(AppwriteModel):
    """
    Function Framework

    Attributes
    ----------
    key : str
        Framework key.
    name : str
        Framework name.
    runtimes : List[Any]
        Runtimes the framework can run on.
    entrypoint : str
        Default entrypoint: the file that starts the app.
    installcommand : str
        Default build command.
    """

    key: str = Field(..., alias='key')
    name: str = Field(..., alias='name')
    runtimes: List[Any] = Field(..., alias='runtimes')
    entrypoint: str = Field(..., alias='entrypoint')
    installcommand: str = Field(..., alias='installCommand')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'key' not in data:
            data['key'] = ''
        if 'name' not in data:
            data['name'] = ''
        if 'runtimes' not in data:
            data['runtimes'] = []
        if 'entrypoint' not in data:
            data['entrypoint'] = ''
        if 'installCommand' not in data and 'installcommand' not in data:
            data['installCommand'] = ''
        return data
