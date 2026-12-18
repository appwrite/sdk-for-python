from typing import Any, Dict, List, Optional, Union, cast, Generic, TypeVar, Type
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .preferences import Preferences
from .billing_plan import BillingPlan
from .billing_limits import BillingLimits

T = TypeVar('T')


class Organization(AppwriteModel, Generic[T]):
    """
    Organization

    Attributes
    ----------
    id : str
        Team ID.
    createdat : str
        Team creation date in ISO 8601 format.
    updatedat : str
        Team update date in ISO 8601 format.
    name : str
        Team name.
    total : float
        Total number of team members.
    prefs : Preferences[T]
        Team preferences as a key-value object
    billingbudget : Optional[float]
        Project budget limit. Null when no budget is set.
    budgetalerts : List[Any]
        Project budget limit
    budgetnotify : List[Any]
        Organization roles whose confirmed members are emailed when a budget alert fires.
    budgetcritical : List[Any]
        Budget alert percentages whose push notifications are critical.
    reviewcreditsoverage : bool
        Whether code reviews keep running past the included review credits and bill the extra. When false, reviews stop at the allowance and no extra credits are billed.
    billingplan : str
        Organization&#039;s billing plan ID.
    billingplanid : str
        Organization&#039;s billing plan ID.
    billingplandetails : BillingPlan
        Organization&#039;s billing plan.
    billingemail : str
        Billing email set for the organization.
    billingstartdate : Optional[str]
        Billing cycle start date.
    billingcurrentinvoicedate : Optional[str]
        Current invoice cycle start date.
    billingnextinvoicedate : Optional[str]
        Next invoice cycle start date.
    billingtrialstartdate : Optional[str]
        Start date of trial.
    billingtrialdays : Optional[float]
        Number of trial days.
    billingaggregationid : Optional[str]
        Current active aggregation id.
    billinginvoiceid : Optional[str]
        Current active aggregation id.
    paymentmethodid : Optional[str]
        Default payment method.
    billingaddressid : Optional[str]
        Default payment method.
    backuppaymentmethodid : Optional[str]
        Backup payment method.
    status : str
        Team status.
    remarks : Optional[str]
        Remarks on team status.
    agreementbaa : Optional[str]
        Organization agreements
    programmanagername : Optional[str]
        Program manager&#039;s name.
    programmanagercalendar : Optional[str]
        Program manager&#039;s calendar link.
    programdiscordchannelname : Optional[str]
        Program&#039;s discord channel name.
    programdiscordchannelurl : Optional[str]
        Program&#039;s discord channel URL.
    educationexpiresat : Optional[str]
        When the education plan ends, for an organization on it.
    billinglimits : Optional[BillingLimits]
        Billing limits reached
    billingplandowngrade : Optional[str]
        Billing plan selected for downgrade.
    billingtaxid : Optional[str]
        Tax Id
    markedfordeletion : bool
        Marked for deletion
    ssorequired : bool
        Whether members on the organization&#039;s verified domains must reach it through single sign-on. Owners are exempt and can always sign in with any method.
    platform : str
        Product with which the organization is associated (appwrite or imagine)
    projects : List[Any]
        Selected projects
    """

    id: str = Field(..., alias='$id')
    createdat: str = Field(..., alias='$createdAt')
    updatedat: str = Field(..., alias='$updatedAt')
    name: str = Field(..., alias='name')
    total: float = Field(..., alias='total')
    prefs: Preferences[T] = Field(..., alias='prefs')
    billingbudget: Optional[float] = Field(default=None, alias='billingBudget')
    budgetalerts: List[Any] = Field(..., alias='budgetAlerts')
    budgetnotify: List[Any] = Field(..., alias='budgetNotify')
    budgetcritical: List[Any] = Field(..., alias='budgetCritical')
    reviewcreditsoverage: bool = Field(..., alias='reviewCreditsOverage')
    billingplan: str = Field(..., alias='billingPlan')
    billingplanid: str = Field(..., alias='billingPlanId')
    billingplandetails: BillingPlan = Field(..., alias='billingPlanDetails')
    billingemail: str = Field(..., alias='billingEmail')
    billingstartdate: Optional[str] = Field(default=None, alias='billingStartDate')
    billingcurrentinvoicedate: Optional[str] = Field(default=None, alias='billingCurrentInvoiceDate')
    billingnextinvoicedate: Optional[str] = Field(default=None, alias='billingNextInvoiceDate')
    billingtrialstartdate: Optional[str] = Field(default=None, alias='billingTrialStartDate')
    billingtrialdays: Optional[float] = Field(default=None, alias='billingTrialDays')
    billingaggregationid: Optional[str] = Field(default=None, alias='billingAggregationId')
    billinginvoiceid: Optional[str] = Field(default=None, alias='billingInvoiceId')
    paymentmethodid: Optional[str] = Field(default=None, alias='paymentMethodId')
    billingaddressid: Optional[str] = Field(default=None, alias='billingAddressId')
    backuppaymentmethodid: Optional[str] = Field(default=None, alias='backupPaymentMethodId')
    status: str = Field(..., alias='status')
    remarks: Optional[str] = Field(default=None, alias='remarks')
    agreementbaa: Optional[str] = Field(default=None, alias='agreementBAA')
    programmanagername: Optional[str] = Field(default=None, alias='programManagerName')
    programmanagercalendar: Optional[str] = Field(default=None, alias='programManagerCalendar')
    programdiscordchannelname: Optional[str] = Field(default=None, alias='programDiscordChannelName')
    programdiscordchannelurl: Optional[str] = Field(default=None, alias='programDiscordChannelUrl')
    educationexpiresat: Optional[str] = Field(default=None, alias='educationExpiresAt')
    billinglimits: Optional[BillingLimits] = Field(default=None, alias='billingLimits')
    billingplandowngrade: Optional[str] = Field(default=None, alias='billingPlanDowngrade')
    billingtaxid: Optional[str] = Field(default=None, alias='billingTaxId')
    markedfordeletion: bool = Field(..., alias='markedForDeletion')
    ssorequired: bool = Field(..., alias='ssoRequired')
    platform: str = Field(..., alias='platform')
    projects: List[Any] = Field(..., alias='projects')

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
        if 'name' not in data:
            data['name'] = ''
        if 'total' not in data:
            data['total'] = 0
        if 'budgetAlerts' not in data and 'budgetalerts' not in data:
            data['budgetAlerts'] = [75]
        if 'budgetNotify' not in data and 'budgetnotify' not in data:
            data['budgetNotify'] = ['owner', 'billing']
        if 'budgetCritical' not in data and 'budgetcritical' not in data:
            data['budgetCritical'] = []
        if 'reviewCreditsOverage' not in data and 'reviewcreditsoverage' not in data:
            data['reviewCreditsOverage'] = True
        if 'billingPlan' not in data and 'billingplan' not in data:
            data['billingPlan'] = 'tier-0'
        if 'billingPlanId' not in data and 'billingplanid' not in data:
            data['billingPlanId'] = 'tier-0'
        if 'billingEmail' not in data and 'billingemail' not in data:
            data['billingEmail'] = ''
        if 'status' not in data:
            data['status'] = 'draft'
        if 'markedForDeletion' not in data and 'markedfordeletion' not in data:
            data['markedForDeletion'] = False
        if 'ssoRequired' not in data and 'ssorequired' not in data:
            data['ssoRequired'] = False
        if 'platform' not in data:
            data['platform'] = 'appwrite'
        if 'projects' not in data:
            data['projects'] = []
        return data

    @classmethod
    def with_data(cls, data: Dict[str, Any], model_type: Type[T] = dict) -> 'Organization[T]':
        """Create Organization instance with typed data."""
        instance = cls.model_validate(data)
        if 'prefs' in data and data['prefs'] is not None:
            instance.prefs = Preferences.with_data(data['prefs'], model_type)
        return instance
