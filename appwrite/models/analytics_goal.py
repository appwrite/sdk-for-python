from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from ..enums.analytics_goal_type import AnalyticsGoalType


class AnalyticsGoal(AppwriteModel):
    """
    AnalyticsGoal

    Attributes
    ----------
    id : str
        Goal ID.
    createdat : str
        Goal creation date in ISO 8601 format.
    updatedat : str
        Goal update date in ISO 8601 format.
    propertyid : str
        ID of the analytics property the goal belongs to.
    name : str
        Goal name.
    type : AnalyticsGoalType
        Goal type: `event` or `page`.
    eventname : str
        Custom event name an `event` goal completes on. Empty for a `page` goal.
    pagepath : str
        Path a `page` goal completes on. Empty for an `event` goal.
    queries : List[Any]
        Custom prop filters the completing event must also match.
    """

    id: str = Field(..., alias='$id')
    createdat: str = Field(..., alias='$createdAt')
    updatedat: str = Field(..., alias='$updatedAt')
    propertyid: str = Field(..., alias='propertyId')
    name: str = Field(..., alias='name')
    type: AnalyticsGoalType = Field(..., alias='type')
    eventname: str = Field(..., alias='eventName')
    pagepath: str = Field(..., alias='pagePath')
    queries: List[Any] = Field(..., alias='queries')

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
        if 'propertyId' not in data and 'propertyid' not in data:
            data['propertyId'] = ''
        if 'name' not in data:
            data['name'] = ''
        if 'type' not in data:
            data['type'] = 'event'
        if 'eventName' not in data and 'eventname' not in data:
            data['eventName'] = ''
        if 'pagePath' not in data and 'pagepath' not in data:
            data['pagePath'] = ''
        if 'queries' not in data:
            data['queries'] = []
        return data
