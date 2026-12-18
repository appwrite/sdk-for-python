from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .proxy_rule_record_region import ProxyRuleRecordRegion


class ProxyRuleRecord(AppwriteModel):
    """
    RuleRecord

    Attributes
    ----------
    id : str
        Record check ID.
    createdat : str
        Record check creation date in ISO 8601 format. The date the record type was first checked for the rule.
    updatedat : str
        Record check update date in ISO 8601 format. The date DNS was last checked for this record.
    type : str
        DNS record type. Possible values are &quot;CNAME&quot;, &quot;A&quot;, &quot;AAAA&quot;, &quot;CAA&quot;, or &quot;TXT&quot;. A TXT record is the domain&#039;s ownership proof: it lives at `_appwrite.&lt;name&gt;` and holds the ID of the project the domain belongs to.
    name : str
        Hostname the record was looked up for. A CAA record that blocks the certificate names the parent it was found on. A TXT record names the domain, and is looked up at `_appwrite.&lt;name&gt;`.
    expected : str
        Value the record is expected to have.
    current : List[Any]
        Values DNS returned for the record type when last checked, at most 10. Empty when none were found.
    regions : Optional[List[ProxyRuleRecordRegion]]
        What each region saw, when the record was checked from several. A record some regions see and others do not yet is still propagating. Empty when it was checked from one region only.
    status : str
        Check status. Possible values are &quot;verified&quot; when the expected value was found, &quot;missing&quot; when no record of the type exists yet, &quot;mismatch&quot; when records exist but none has the expected value, &quot;misplaced&quot; when no record exists but one was found at the domain followed by its zone, as DNS providers do when the full domain is entered as the host, or &quot;failed&quot; when the lookup itself failed.
    message : str
        Why the check did not pass. Empty when verified.
    required : bool
        Whether the record must be verified on its own. Records that are not required are alternatives: the domain passes when any one of them is verified.
    """

    id: str = Field(..., alias='$id')
    createdat: str = Field(..., alias='$createdAt')
    updatedat: str = Field(..., alias='$updatedAt')
    type: str = Field(..., alias='type')
    name: str = Field(..., alias='name')
    expected: str = Field(..., alias='expected')
    current: List[Any] = Field(..., alias='current')
    regions: Optional[List[ProxyRuleRecordRegion]] = Field(default=None, alias='regions')
    status: str = Field(..., alias='status')
    message: str = Field(..., alias='message')
    required: bool = Field(..., alias='required')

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
        if 'type' not in data:
            data['type'] = ''
        if 'name' not in data:
            data['name'] = ''
        if 'expected' not in data:
            data['expected'] = ''
        if 'current' not in data:
            data['current'] = []
        if 'status' not in data:
            data['status'] = ''
        if 'message' not in data:
            data['message'] = ''
        if 'required' not in data:
            data['required'] = False
        return data
