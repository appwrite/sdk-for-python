from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class Sandbox(AppwriteModel):
    """
    Sandbox

    Attributes
    ----------
    id : str
        Sandbox ID.
    createdat : str
        Sandbox creation date in ISO 8601 format.
    updatedat : str
        Sandbox update date in ISO 8601 format.
    image : str
        Image the sandbox runs.
    specification : str
        CPU and memory size of the sandbox.
    status : str
        Sandbox status. Possible values: creating, ready, failed, stopping, stopped, starting, deleting. A stopped sandbox keeps its files and starts again on the next call that uses it.
    url : str
        URL the sandbox serves its own exec, files and processes API on, for direct access without going through Appwrite. Anyone holding it can run commands in the sandbox, so treat it as a secret. Empty in lists, and until the sandbox is ready.
    timeout : float
        Maximum duration of one request to the sandbox URL, in seconds. 0 means no limit.
    idletimeout : float
        Seconds without traffic after which the sandbox is stopped.
    stoppedat : Optional[str]
        When the sandbox was last stopped, in ISO 8601 format. Empty while it runs.
    storage : float
        Size in bytes of the files the sandbox saved when it last stopped.
    """

    id: str = Field(..., alias='$id')
    createdat: str = Field(..., alias='$createdAt')
    updatedat: str = Field(..., alias='$updatedAt')
    image: str = Field(..., alias='image')
    specification: str = Field(..., alias='specification')
    status: str = Field(..., alias='status')
    url: str = Field(..., alias='url')
    timeout: float = Field(..., alias='timeout')
    idletimeout: float = Field(..., alias='idleTimeout')
    stoppedat: Optional[str] = Field(default=None, alias='stoppedAt')
    storage: float = Field(..., alias='storage')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if '$id' not in data and 'id' not in data:
            data['$id'] = ''
        if '$createdAt' not in data and 'createdat' not in data:
            data['$createdAt'] = ''
        if '$updatedAt' not in data and 'updatedat' not in data:
            data['$updatedAt'] = ''
        if 'image' not in data:
            data['image'] = ''
        if 'specification' not in data:
            data['specification'] = ''
        if 'status' not in data:
            data['status'] = ''
        if 'url' not in data:
            data['url'] = ''
        if 'timeout' not in data:
            data['timeout'] = 0
        if 'idleTimeout' not in data and 'idletimeout' not in data:
            data['idleTimeout'] = 0
        if 'storage' not in data:
            data['storage'] = 0
        return data
