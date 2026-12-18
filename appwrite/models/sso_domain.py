from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from ..enums.sso_domain_status import SsoDomainStatus


class SsoDomain(AppwriteModel):
    """
    SSODomain

    Attributes
    ----------
    id : str
        Domain ID.
    createdat : str
        Domain creation time in ISO 8601 format.
    updatedat : str
        Domain update time in ISO 8601 format.
    teamid : str
        ID of the team that claimed the domain.
    domain : str
        Domain, for example `example.com`.
    status : SsoDomainStatus
        Whether the TXT record proved the team owns the domain: `unverified` or `verified`.
    recordname : str
        Name of the TXT record that proves ownership of the domain.
    recordvalue : str
        Value of the TXT record that proves ownership of the domain.
    """

    id: str = Field(..., alias='$id')
    createdat: str = Field(..., alias='$createdAt')
    updatedat: str = Field(..., alias='$updatedAt')
    teamid: str = Field(..., alias='teamId')
    domain: str = Field(..., alias='domain')
    status: SsoDomainStatus = Field(..., alias='status')
    recordname: str = Field(..., alias='recordName')
    recordvalue: str = Field(..., alias='recordValue')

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
        if 'teamId' not in data and 'teamid' not in data:
            data['teamId'] = ''
        if 'domain' not in data:
            data['domain'] = ''
        if 'status' not in data:
            data['status'] = 'unverified'
        if 'recordName' not in data and 'recordname' not in data:
            data['recordName'] = ''
        if 'recordValue' not in data and 'recordvalue' not in data:
            data['recordValue'] = ''
        return data
