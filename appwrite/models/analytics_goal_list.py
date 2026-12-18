from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .analytics_goal import AnalyticsGoal


class AnalyticsGoalList(AppwriteModel):
    """
    Analytics goals list

    Attributes
    ----------
    total : float
        Total number of goals that matched your query.
    goals : List[AnalyticsGoal]
        List of goals.
    """

    total: float = Field(..., alias='total')
    goals: List[AnalyticsGoal] = Field(..., alias='goals')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'total' not in data:
            data['total'] = 0
        if 'goals' not in data:
            data['goals'] = []
        return data
