from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class QrToken(AppwriteModel):
    """
    QR Token

    Attributes
    ----------
    id : str
        QR token ID.
    createdat : str
        QR token creation date in ISO 8601 format.
    secret : str
        QR token secret. Only included when the token is created. Keep it on the device that is signing in: it reads the token status and, once the token is approved, it is exchanged for a session with the create session endpoint.
    url : str
        URL to show as a QR code. It is the URL the token was created with, with the token ID added as the `tokenId` query parameter.
    phrase : str
        Security phrase of the token. Empty if a security phrase was not requested when creating the token. Show it on both devices so the user can confirm they match before approving.
    status : str
        QR token status. Possible values are: `pending`, `approved`, `rejected`, or `expired`.
    expire : str
        QR token expiration date in ISO 8601 format.
    ip : str
        IP in use when the token was created: the IP of the device that is signing in.
    oscode : str
        Operating system code name. View list of [available options](https://github.com/appwrite/appwrite/blob/master/docs/lists/os.json).
    osname : str
        Operating system name.
    osversion : str
        Operating system version.
    clienttype : str
        Client type.
    clientcode : str
        Client code name. View list of [available options](https://github.com/appwrite/appwrite/blob/master/docs/lists/clients.json).
    clientname : str
        Client name.
    clientversion : str
        Client version.
    clientengine : str
        Client engine name.
    clientengineversion : str
        Client engine version.
    devicename : str
        Device name.
    devicebrand : str
        Device brand name.
    devicemodel : str
        Device model name.
    countrycode : str
        Country two-character ISO 3166-1 alpha code.
    countryname : str
        Country name.
    """

    id: str = Field(..., alias='$id')
    createdat: str = Field(..., alias='$createdAt')
    secret: str = Field(..., alias='secret', json_schema_extra={'format': 'password'})
    url: str = Field(..., alias='url')
    phrase: str = Field(..., alias='phrase')
    status: str = Field(..., alias='status')
    expire: str = Field(..., alias='expire')
    ip: str = Field(..., alias='ip')
    oscode: str = Field(..., alias='osCode')
    osname: str = Field(..., alias='osName')
    osversion: str = Field(..., alias='osVersion')
    clienttype: str = Field(..., alias='clientType')
    clientcode: str = Field(..., alias='clientCode')
    clientname: str = Field(..., alias='clientName')
    clientversion: str = Field(..., alias='clientVersion')
    clientengine: str = Field(..., alias='clientEngine')
    clientengineversion: str = Field(..., alias='clientEngineVersion')
    devicename: str = Field(..., alias='deviceName')
    devicebrand: str = Field(..., alias='deviceBrand')
    devicemodel: str = Field(..., alias='deviceModel')
    countrycode: str = Field(..., alias='countryCode')
    countryname: str = Field(..., alias='countryName')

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
        if 'secret' not in data:
            data['secret'] = ''
        if 'url' not in data:
            data['url'] = ''
        if 'phrase' not in data:
            data['phrase'] = ''
        if 'status' not in data:
            data['status'] = 'pending'
        if 'expire' not in data:
            data['expire'] = ''
        if 'ip' not in data:
            data['ip'] = ''
        if 'osCode' not in data and 'oscode' not in data:
            data['osCode'] = ''
        if 'osName' not in data and 'osname' not in data:
            data['osName'] = ''
        if 'osVersion' not in data and 'osversion' not in data:
            data['osVersion'] = ''
        if 'clientType' not in data and 'clienttype' not in data:
            data['clientType'] = ''
        if 'clientCode' not in data and 'clientcode' not in data:
            data['clientCode'] = ''
        if 'clientName' not in data and 'clientname' not in data:
            data['clientName'] = ''
        if 'clientVersion' not in data and 'clientversion' not in data:
            data['clientVersion'] = ''
        if 'clientEngine' not in data and 'clientengine' not in data:
            data['clientEngine'] = ''
        if 'clientEngineVersion' not in data and 'clientengineversion' not in data:
            data['clientEngineVersion'] = ''
        if 'deviceName' not in data and 'devicename' not in data:
            data['deviceName'] = ''
        if 'deviceBrand' not in data and 'devicebrand' not in data:
            data['deviceBrand'] = ''
        if 'deviceModel' not in data and 'devicemodel' not in data:
            data['deviceModel'] = ''
        if 'countryCode' not in data and 'countrycode' not in data:
            data['countryCode'] = ''
        if 'countryName' not in data and 'countryname' not in data:
            data['countryName'] = ''
        return data
