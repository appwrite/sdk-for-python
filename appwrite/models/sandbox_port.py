from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class SandboxPort(AppwriteModel):
    """
    Sandbox port

    Attributes
    ----------
    port : float
        TCP port in the sandbox.
    listening : bool
        Whether something in the sandbox listens on the port, such as a dev server. Reported when ports are listed; false when a port is exposed.
    exposed : bool
        Whether the port is reachable from the internet at its URL.
    url : str
        Public URL of an exposed port. Anyone with it can open the port, and only this port: it never grants access to commands in the sandbox. Empty when the port is not exposed.
    """

    port: float = Field(..., alias='port')
    listening: bool = Field(..., alias='listening')
    exposed: bool = Field(..., alias='exposed')
    url: str = Field(..., alias='url')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'port' not in data:
            data['port'] = 0
        if 'listening' not in data:
            data['listening'] = False
        if 'exposed' not in data:
            data['exposed'] = False
        if 'url' not in data:
            data['url'] = ''
        return data
