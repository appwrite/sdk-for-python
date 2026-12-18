from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .sso_domain import SsoDomain


class SsoDomainList(AppwriteModel):
    """
    SSO domains list

    Attributes
    ----------
    total : float
        Total number of domains that matched your query.
    domains : List[SsoDomain]
        List of domains.
    """

    total: float = Field(..., alias='total')
    domains: List[SsoDomain] = Field(..., alias='domains')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'total' not in data:
            data['total'] = 0
        if 'domains' not in data:
            data['domains'] = []
        return data
