from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .metric import Metric


class UsageApp(AppwriteModel):
    """
    UsageApp

    Attributes
    ----------
    range : str
        Time range of the usage stats.
    installationstotal : float
        Current number of teams that have the application installed.
    userstotal : float
        Current number of users who have authorized the application.
    installations : List[Metric]
        Number of installations at the end of each period.
    users : List[Metric]
        Number of authorized users at the end of each period.
    """

    range: str = Field(..., alias='range')
    installationstotal: float = Field(..., alias='installationsTotal')
    userstotal: float = Field(..., alias='usersTotal')
    installations: List[Metric] = Field(..., alias='installations')
    users: List[Metric] = Field(..., alias='users')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'range' not in data:
            data['range'] = ''
        if 'installationsTotal' not in data and 'installationstotal' not in data:
            data['installationsTotal'] = 0
        if 'usersTotal' not in data and 'userstotal' not in data:
            data['usersTotal'] = 0
        if 'installations' not in data:
            data['installations'] = []
        if 'users' not in data:
            data['users'] = []
        return data
