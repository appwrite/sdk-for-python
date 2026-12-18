from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from ..enums.ai_region import AIRegion


class PolicyAiData(AppwriteModel):
    """
    Policy AI Data

    Attributes
    ----------
    id : str
        Policy ID.
    retention : bool
        Whether models that may keep the data may be used.
    regions : List[AIRegion]
        Regions models must run in. Empty when any region is allowed.
    training : bool
        Whether models that may train on the data may be used.
    """

    id: str = Field(..., alias='$id')
    retention: bool = Field(..., alias='retention')
    regions: List[AIRegion] = Field(..., alias='regions')
    training: bool = Field(..., alias='training')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if '$id' not in data and 'id' not in data:
            data['$id'] = ''
        if 'retention' not in data:
            data['retention'] = True
        if 'regions' not in data:
            data['regions'] = []
        if 'training' not in data:
            data['training'] = True
        return data
