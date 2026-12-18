from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from ..enums.proxy_rule_deployment_resource_type import ProxyRuleDeploymentResourceType
from ..enums.proxy_rule_status import ProxyRuleStatus
from .proxy_rule_record import ProxyRuleRecord
from ..enums.proxy_rule_protocol import ProxyRuleProtocol


class ProxyRule(AppwriteModel):
    """
    Rule

    Attributes
    ----------
    id : str
        Rule ID.
    createdat : str
        Rule creation date in ISO 8601 format.
    updatedat : str
        Rule update date in ISO 8601 format.
    domain : str
        Domain name.
    type : str
        Action definition for the rule. Possible values are &quot;api&quot;, &quot;deployment&quot;, or &quot;redirect&quot;
    trigger : str
        Defines how the rule was created. Possible values are &quot;manual&quot; or &quot;deployment&quot;
    redirecturl : str
        URL to redirect to. Used if type is &quot;redirect&quot;
    redirectstatuscode : float
        Status code to apply during redirect. Used if type is &quot;redirect&quot;
    deploymentid : str
        ID of deployment. Used if type is &quot;deployment&quot;
    deploymentresourcetype : Optional[ProxyRuleDeploymentResourceType]
        Type of deployment resource: function, site, dedicatedDatabase, or sandbox.
    deploymentresourceid : str
        ID of deployment&#039;s resource (site or function ID). Used if type is &quot;deployment&quot;
    deploymentvcsproviderbranch : str
        Name of Git branch that updates rule. Used if type is &quot;deployment&quot;
    status : ProxyRuleStatus
        Domain verification status. Possible values are &quot;unverified&quot;, &quot;verifying&quot;, &quot;verified&quot;
    logs : str
        Logs from rule verification or certificate generation. Certificate generation logs are prioritized if both are available.
    renewat : str
        Certificate auto-renewal date in ISO 8601 format.
    expireat : str
        Certificate expiry date in ISO 8601 format. Empty when unknown or not checked yet.
    certificatestatus : str
        Certificate status, as last reported by the certificate provider. Possible values are &quot;pending&quot;, &quot;processing&quot;, &quot;issued&quot;, &quot;renewing&quot;, &quot;expiring&quot;, &quot;blocked&quot;, &quot;failed&quot;, or &quot;unknown&quot;. &quot;expiring&quot; means the certificate expires soon, or has already expired, and the provider has not renewed it yet, &quot;blocked&quot; means the provider waits on a DNS record from the domain owner, and &quot;failed&quot; means the provider stopped trying or the last issuance or renewal attempt failed. Empty until the certificate is next checked.
    records : Optional[List[ProxyRuleRecord]]
        DNS records the domain was last verified against, with what DNS returned for each. The CAA record, when listed, is required. CNAME, A and AAAA records are alternatives: the domain is verified when any one of them is. A TXT ownership record is listed once another project tried to add the domain: while it is required, the domain verifies only when the TXT record also resolves to this project. Empty until the domain is first checked.
    protocol : ProxyRuleProtocol
        Ingress protocol for the rule.
    """

    id: str = Field(..., alias='$id')
    createdat: str = Field(..., alias='$createdAt')
    updatedat: str = Field(..., alias='$updatedAt')
    domain: str = Field(..., alias='domain')
    type: str = Field(..., alias='type')
    trigger: str = Field(..., alias='trigger')
    redirecturl: str = Field(..., alias='redirectUrl')
    redirectstatuscode: float = Field(..., alias='redirectStatusCode')
    deploymentid: str = Field(..., alias='deploymentId')
    deploymentresourcetype: Optional[ProxyRuleDeploymentResourceType] = Field(
        default=None,
        alias='deploymentResourceType',
    )
    deploymentresourceid: str = Field(..., alias='deploymentResourceId')
    deploymentvcsproviderbranch: str = Field(..., alias='deploymentVcsProviderBranch')
    status: ProxyRuleStatus = Field(..., alias='status')
    logs: str = Field(..., alias='logs')
    renewat: str = Field(..., alias='renewAt')
    expireat: str = Field(..., alias='expireAt')
    certificatestatus: str = Field(..., alias='certificateStatus')
    records: Optional[List[ProxyRuleRecord]] = Field(default=None, alias='records')
    protocol: ProxyRuleProtocol = Field(..., alias='protocol')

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
        if 'domain' not in data:
            data['domain'] = ''
        if 'type' not in data:
            data['type'] = ''
        if 'trigger' not in data:
            data['trigger'] = ''
        if 'redirectUrl' not in data and 'redirecturl' not in data:
            data['redirectUrl'] = ''
        if 'redirectStatusCode' not in data and 'redirectstatuscode' not in data:
            data['redirectStatusCode'] = 301
        if 'deploymentId' not in data and 'deploymentid' not in data:
            data['deploymentId'] = ''
        if 'deploymentResourceId' not in data and 'deploymentresourceid' not in data:
            data['deploymentResourceId'] = ''
        if 'deploymentVcsProviderBranch' not in data and 'deploymentvcsproviderbranch' not in data:
            data['deploymentVcsProviderBranch'] = ''
        if 'status' not in data:
            data['status'] = 'unverified'
        if 'logs' not in data:
            data['logs'] = ''
        if 'expireAt' not in data and 'expireat' not in data:
            data['expireAt'] = ''
        if 'certificateStatus' not in data and 'certificatestatus' not in data:
            data['certificateStatus'] = ''
        if 'protocol' not in data:
            data['protocol'] = 'http'
        return data
