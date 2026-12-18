from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class RuntimeLog(AppwriteModel):
    """
    RuntimeLog

    Attributes
    ----------
    id : str
        Log ID.
    resourcetype : str
        Resource type: functions, sites or databases.
    resourceid : str
        Resource ID.
    resourceinternalid : str
        Resource internal ID.
    deploymentid : str
        Deployment ID. Empty for databases, which have no deployments.
    region : str
        Region the runtime ran in when it wrote the log.
    timestamp : str
        Log timestamp.
    stream : str
        Log stream.
    message : str
        Log message.
    """

    id: str = Field(..., alias='$id')
    resourcetype: str = Field(..., alias='resourceType')
    resourceid: str = Field(..., alias='resourceId')
    resourceinternalid: str = Field(..., alias='resourceInternalId')
    deploymentid: str = Field(..., alias='deploymentId')
    region: str = Field(..., alias='region')
    timestamp: str = Field(..., alias='timestamp')
    stream: str = Field(..., alias='stream')
    message: str = Field(..., alias='message')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if '$id' not in data and 'id' not in data:
            data['$id'] = ''
        if 'resourceType' not in data and 'resourcetype' not in data:
            data['resourceType'] = ''
        if 'resourceId' not in data and 'resourceid' not in data:
            data['resourceId'] = ''
        if 'resourceInternalId' not in data and 'resourceinternalid' not in data:
            data['resourceInternalId'] = ''
        if 'deploymentId' not in data and 'deploymentid' not in data:
            data['deploymentId'] = ''
        if 'region' not in data:
            data['region'] = ''
        if 'timestamp' not in data:
            data['timestamp'] = ''
        if 'stream' not in data:
            data['stream'] = ''
        if 'message' not in data:
            data['message'] = ''
        return data
