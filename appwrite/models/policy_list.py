from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
from .policy_password_dictionary import PolicyPasswordDictionary
from .policy_password_history import PolicyPasswordHistory
from .policy_password_strength import PolicyPasswordStrength
from .policy_password_personal_data import PolicyPasswordPersonalData
from .policy_password_pwned import PolicyPasswordPwned
from .policy_password_rotation import PolicyPasswordRotation
from .policy_session_alert import PolicySessionAlert
from .policy_session_duration import PolicySessionDuration
from .policy_session_invalidation import PolicySessionInvalidation
from .policy_session_limit import PolicySessionLimit
from .policy_user_limit import PolicyUserLimit
from .policy_membership_privacy import PolicyMembershipPrivacy
from .policy_mfa_factors import PolicyMfaFactors
from .policy_deny_aliased_email import PolicyDenyAliasedEmail
from .policy_deny_disposable_email import PolicyDenyDisposableEmail
from .policy_deny_free_email import PolicyDenyFreeEmail
from .policy_deny_corporate_email import PolicyDenyCorporateEmail
from .policy_deny_realtime_guests import PolicyDenyRealtimeGuests
from .policy_passkey import PolicyPasskey
from .policy_account_devices import PolicyAccountDevices
from .policy_ai_data import PolicyAiData


class PolicyList(AppwriteModel):
    """
    Policies List

    Attributes
    ----------
    total : float
        Total number of policies in the given project.
    policies : List[Union[PolicyPasswordDictionary, PolicyPasswordHistory, PolicyPasswordStrength, PolicyPasswordPersonalData, PolicyPasswordPwned, PolicyPasswordRotation, PolicySessionAlert, PolicySessionDuration, PolicySessionInvalidation, PolicySessionLimit, PolicyUserLimit, PolicyMembershipPrivacy, PolicyMfaFactors, PolicyDenyAliasedEmail, PolicyDenyDisposableEmail, PolicyDenyFreeEmail, PolicyDenyCorporateEmail, PolicyDenyRealtimeGuests, PolicyPasskey, PolicyAccountDevices, PolicyAiData]]
        List of policies.
    """

    total: float = Field(..., alias='total')
    policies: List[
        Union[
            PolicyPasswordDictionary,
            PolicyPasswordHistory,
            PolicyPasswordStrength,
            PolicyPasswordPersonalData,
            PolicyPasswordPwned,
            PolicyPasswordRotation,
            PolicySessionAlert,
            PolicySessionDuration,
            PolicySessionInvalidation,
            PolicySessionLimit,
            PolicyUserLimit,
            PolicyMembershipPrivacy,
            PolicyMfaFactors,
            PolicyDenyAliasedEmail,
            PolicyDenyDisposableEmail,
            PolicyDenyFreeEmail,
            PolicyDenyCorporateEmail,
            PolicyDenyRealtimeGuests,
            PolicyPasskey,
            PolicyAccountDevices,
            PolicyAiData,
        ]
    ] = Field(..., alias='policies')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'total' not in data:
            data['total'] = 0
        if 'policies' not in data:
            data['policies'] = []
        return data
