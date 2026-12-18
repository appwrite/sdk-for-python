from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from ..enums.sso_provider_type import SsoProviderType


class SsoProvider(AppwriteModel):
    """
    SSOProvider

    Attributes
    ----------
    id : str
        Identity provider ID.
    createdat : str
        Identity provider creation time in ISO 8601 format.
    updatedat : str
        Identity provider update time in ISO 8601 format.
    teamid : str
        ID of the team the identity provider signs people in to.
    type : SsoProviderType
        Protocol the identity provider speaks.
    name : str
        Name people see when they choose how to sign in.
    roles : List[Any]
        Roles people get when they join the team through this identity provider.
    enabled : bool
        Whether people can sign in through the identity provider.
    oidcclientid : str
        Client ID of the OpenID Connect application registered at the identity provider.
    oidcclientsecretset : bool
        Whether an OpenID Connect client secret is stored. The secret itself is never returned.
    oidcwellknownurl : str
        OpenID Connect discovery URL.
    oidcauthorizationurl : str
        OpenID Connect authorization endpoint, overriding the one from the discovery URL.
    oidctokenurl : str
        OpenID Connect token endpoint, overriding the one from the discovery URL.
    oidcuserinfourl : str
        OpenID Connect user info endpoint, overriding the one from the discovery URL.
    """

    id: str = Field(..., alias='$id')
    createdat: str = Field(..., alias='$createdAt')
    updatedat: str = Field(..., alias='$updatedAt')
    teamid: str = Field(..., alias='teamId')
    type: SsoProviderType = Field(..., alias='type')
    name: str = Field(..., alias='name')
    roles: List[Any] = Field(..., alias='roles')
    enabled: bool = Field(..., alias='enabled')
    oidcclientid: str = Field(..., alias='oidcClientId')
    oidcclientsecretset: bool = Field(..., alias='oidcClientSecretSet')
    oidcwellknownurl: str = Field(..., alias='oidcWellKnownURL')
    oidcauthorizationurl: str = Field(..., alias='oidcAuthorizationURL')
    oidctokenurl: str = Field(..., alias='oidcTokenURL')
    oidcuserinfourl: str = Field(..., alias='oidcUserInfoURL')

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
        if 'type' not in data:
            data['type'] = 'oidc'
        if 'name' not in data:
            data['name'] = ''
        if 'roles' not in data:
            data['roles'] = []
        if 'enabled' not in data:
            data['enabled'] = False
        if 'oidcClientId' not in data and 'oidcclientid' not in data:
            data['oidcClientId'] = ''
        if 'oidcClientSecretSet' not in data and 'oidcclientsecretset' not in data:
            data['oidcClientSecretSet'] = False
        if 'oidcWellKnownURL' not in data and 'oidcwellknownurl' not in data:
            data['oidcWellKnownURL'] = ''
        if 'oidcAuthorizationURL' not in data and 'oidcauthorizationurl' not in data:
            data['oidcAuthorizationURL'] = ''
        if 'oidcTokenURL' not in data and 'oidctokenurl' not in data:
            data['oidcTokenURL'] = ''
        if 'oidcUserInfoURL' not in data and 'oidcuserinfourl' not in data:
            data['oidcUserInfoURL'] = ''
        return data
