from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class QrTokenApproval(AppwriteModel):
    """
    QR Token Approval

    Attributes
    ----------
    tokenid : str
        QR token ID.
    status : str
        QR token status. Possible values are: `pending`, `approved`, `rejected`, or `expired`.
    userid : str
        ID of the user who approved the token. Empty unless the token is approved.
    """

    tokenid: str = Field(..., alias='tokenId')
    status: str = Field(..., alias='status')
    userid: str = Field(..., alias='userId')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'tokenId' not in data and 'tokenid' not in data:
            data['tokenId'] = ''
        if 'status' not in data:
            data['status'] = 'pending'
        if 'userId' not in data and 'userid' not in data:
            data['userId'] = ''
        return data
