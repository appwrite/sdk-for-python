from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel


class DedicatedDatabasePooler(AppwriteModel):
    """
    PoolerConfig

    Attributes
    ----------
    enabled : bool
        Whether connection pooling is enabled.
    mode : str
        Connection pool mode. Possible values: transaction (releases connections back to pool after each transaction), session (holds connections for the entire client session).
    maxconnections : float
        Client-connection ceiling the pooler accepts. Enforced on MySQL and MariaDB; on PostgreSQL the pooler has no client cap, so this reports the database&#039;s advertised networkMaxConnections and cannot be set here.
    defaultpoolsize : float
        Default pool size per user.
    port : float
        Pooler listening port.
    readwritesplitting : bool
        Whether SELECTs are routed to HA replicas while writes and locked reads stay on the primary. Active only when HA is enabled.
    """

    enabled: bool = Field(..., alias='enabled')
    mode: str = Field(..., alias='mode')
    maxconnections: float = Field(..., alias='maxConnections')
    defaultpoolsize: float = Field(..., alias='defaultPoolSize')
    port: float = Field(..., alias='port')
    readwritesplitting: bool = Field(..., alias='readWriteSplitting')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'enabled' not in data:
            data['enabled'] = False
        if 'mode' not in data:
            data['mode'] = 'transaction'
        if 'maxConnections' not in data and 'maxconnections' not in data:
            data['maxConnections'] = 100
        if 'defaultPoolSize' not in data and 'defaultpoolsize' not in data:
            data['defaultPoolSize'] = 20
        if 'port' not in data:
            data['port'] = 6432
        if 'readWriteSplitting' not in data and 'readwritesplitting' not in data:
            data['readWriteSplitting'] = False
        return data
