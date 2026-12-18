from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class BillingPlanSupportedAddons(AppwriteModel):
    """
    BillingPlanSupportedAddons

    Attributes
    ----------
    baa : bool
        Whether the plan supports BAA (Business Associate Agreement) addon
    premiumgeodb : bool
        Whether the plan supports Premium Geo DB addon (project-level)
    premiumgeodborg : bool
        Whether the plan supports Premium Geo DB addon (organization-level)
    sso : bool
        Whether the plan supports the Single sign-on addon (project-level)
    ssoorg : bool
        Whether the plan supports the Single sign-on addon (organization-level)
    backup_recovery : bool
        Whether the plan supports the backup and recovery addon
    ldap : bool
        Whether the plan supports the LDAP addon (project-level)
    """

    baa: bool = Field(..., alias='baa')
    premiumgeodb: bool = Field(..., alias='premiumGeoDB')
    premiumgeodborg: bool = Field(..., alias='premiumGeoDBOrg')
    sso: bool = Field(..., alias='sso')
    ssoorg: bool = Field(..., alias='ssoOrg')
    backup_recovery: bool = Field(..., alias='backup_recovery')
    ldap: bool = Field(..., alias='ldap')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'baa' not in data:
            data['baa'] = False
        if 'premiumGeoDB' not in data and 'premiumgeodb' not in data:
            data['premiumGeoDB'] = False
        if 'premiumGeoDBOrg' not in data and 'premiumgeodborg' not in data:
            data['premiumGeoDBOrg'] = False
        if 'sso' not in data:
            data['sso'] = False
        if 'ssoOrg' not in data and 'ssoorg' not in data:
            data['ssoOrg'] = False
        if 'backup_recovery' not in data:
            data['backup_recovery'] = False
        if 'ldap' not in data:
            data['ldap'] = False
        return data
