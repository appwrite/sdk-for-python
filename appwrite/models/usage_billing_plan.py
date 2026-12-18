from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr

from .base_model import AppwriteModel
from .additional_resource import AdditionalResource


class UsageBillingPlan(AppwriteModel):
    """
    usageBillingPlan

    Attributes
    ----------
    bandwidth : Optional[AdditionalResource]
        Bandwidth additional resources
    executions : Optional[AdditionalResource]
        Executions additional resources
    member : Optional[AdditionalResource]
        Member additional resources
    realtime : Optional[AdditionalResource]
        Realtime additional resources
    realtimemessages : Optional[AdditionalResource]
        Realtime messages additional resources
    realtimebandwidth : Optional[AdditionalResource]
        Realtime bandwidth additional resources
    storage : Optional[AdditionalResource]
        Storage additional resources
    users : Optional[AdditionalResource]
        User additional resources
    gbhours : Optional[AdditionalResource]
        GBHour additional resources
    imagetransformations : Optional[AdditionalResource]
        Image transformation additional resources
    credits : Optional[AdditionalResource]
        Credits additional resources
    analyticsevents : Optional[AdditionalResource]
        Analytics event additional resources
    reviewcredits : Optional[AdditionalResource]
        Review credit additional resources
    screenshotsgenerated : Optional[AdditionalResource]
        Generated screenshot additional resources
    databaseswrites : Optional[AdditionalResource]
        Database write additional resources
    databasesreads : Optional[AdditionalResource]
        Database read additional resources
    embeddingsnomictokens : Optional[AdditionalResource]
        Nomic text embedding token additional resources
    embeddingsminilmtokens : Optional[AdditionalResource]
        MiniLM text embedding token additional resources
    dedicateddbstorage : Optional[AdditionalResource]
        Dedicated database storage additional resources
    dedicateddbbandwidth : Optional[AdditionalResource]
        Dedicated database bandwidth additional resources
    dedicateddbreplica : Optional[AdditionalResource]
        Dedicated database replica additional resources
    dedicateddbcrossregionreplica : Optional[AdditionalResource]
        Dedicated database cross-region replica additional resources
    dedicateddbpitr : Optional[AdditionalResource]
        Dedicated database point-in-time recovery additional resources
    dedicateddbextensions : Optional[AdditionalResource]
        Dedicated database extension additional resources
    """

    bandwidth: Optional[AdditionalResource] = Field(default=None, alias='bandwidth')
    executions: Optional[AdditionalResource] = Field(default=None, alias='executions')
    member: Optional[AdditionalResource] = Field(default=None, alias='member')
    realtime: Optional[AdditionalResource] = Field(default=None, alias='realtime')
    realtimemessages: Optional[AdditionalResource] = Field(default=None, alias='realtimeMessages')
    realtimebandwidth: Optional[AdditionalResource] = Field(default=None, alias='realtimeBandwidth')
    storage: Optional[AdditionalResource] = Field(default=None, alias='storage')
    users: Optional[AdditionalResource] = Field(default=None, alias='users')
    gbhours: Optional[AdditionalResource] = Field(default=None, alias='GBHours')
    imagetransformations: Optional[AdditionalResource] = Field(default=None, alias='imageTransformations')
    credits: Optional[AdditionalResource] = Field(default=None, alias='credits')
    analyticsevents: Optional[AdditionalResource] = Field(default=None, alias='analyticsEvents')
    reviewcredits: Optional[AdditionalResource] = Field(default=None, alias='reviewCredits')
    screenshotsgenerated: Optional[AdditionalResource] = Field(default=None, alias='screenshotsGenerated')
    databaseswrites: Optional[AdditionalResource] = Field(default=None, alias='databasesWrites')
    databasesreads: Optional[AdditionalResource] = Field(default=None, alias='databasesReads')
    embeddingsnomictokens: Optional[AdditionalResource] = Field(default=None, alias='embeddingsNomicTokens')
    embeddingsminilmtokens: Optional[AdditionalResource] = Field(default=None, alias='embeddingsMinilmTokens')
    dedicateddbstorage: Optional[AdditionalResource] = Field(default=None, alias='dedicatedDbStorage')
    dedicateddbbandwidth: Optional[AdditionalResource] = Field(default=None, alias='dedicatedDbBandwidth')
    dedicateddbreplica: Optional[AdditionalResource] = Field(default=None, alias='dedicatedDbReplica')
    dedicateddbcrossregionreplica: Optional[AdditionalResource] = Field(
        default=None,
        alias='dedicatedDbCrossRegionReplica',
    )
    dedicateddbpitr: Optional[AdditionalResource] = Field(default=None, alias='dedicatedDbPitr')
    dedicateddbextensions: Optional[AdditionalResource] = Field(default=None, alias='dedicatedDbExtensions')
