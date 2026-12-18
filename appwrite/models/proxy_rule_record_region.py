from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class ProxyRuleRecordRegion(AppwriteModel):
    """
    RuleRecordRegion

    Attributes
    ----------
    id : str
        Region ID.
    name : str
        Region name.
    status : str
        What the region saw. Possible values are &quot;verified&quot; when it found the expected value, &quot;missing&quot; when it found no record of the type, &quot;mismatch&quot; when it found records without the expected value, or &quot;failed&quot; when its lookup failed.
    current : List[Any]
        Values the region found for the record type, at most 10. Empty when it found none.
    """

    id: str = Field(..., alias='id')
    name: str = Field(..., alias='name')
    status: str = Field(..., alias='status')
    current: List[Any] = Field(..., alias='current')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'id' not in data:
            data['id'] = ''
        if 'name' not in data:
            data['name'] = ''
        if 'status' not in data:
            data['status'] = ''
        if 'current' not in data:
            data['current'] = []
        return data
