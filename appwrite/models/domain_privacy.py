from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class DomainPrivacy(AppwriteModel):
    """
    domainPrivacy

    Attributes
    ----------
    enabled : bool
        Whether the registrant&#039;s contact details are hidden in WHOIS.
    """

    enabled: bool = Field(..., alias='enabled')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'enabled' not in data:
            data['enabled'] = False
        return data
