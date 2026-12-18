from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .sso_provider import SsoProvider


class SsoProviderList(AppwriteModel):
    """
    SSO providers list

    Attributes
    ----------
    total : float
        Total number of providers that matched your query.
    providers : List[SsoProvider]
        List of providers.
    """

    total: float = Field(..., alias='total')
    providers: List[SsoProvider] = Field(..., alias='providers')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'total' not in data:
            data['total'] = 0
        if 'providers' not in data:
            data['providers'] = []
        return data
