from .base_model import AppwriteModel
from .row_list import RowList
from .document_list import DocumentList
from .presence_list import PresenceList
from .table_list import TableList
from .collection_list import CollectionList
from .database_list import DatabaseList
from .index_list import IndexList
from .column_index_list import ColumnIndexList
from .user_list import UserList
from .session_list import SessionList
from .identity_list import IdentityList
from .file_list import FileList
from .bucket_list import BucketList
from .resource_token_list import ResourceTokenList
from .video_list import VideoList
from .video_codec_list import VideoCodecList
from .video_profile_list import VideoProfileList
from .video_rendition_list import VideoRenditionList
from .video_caption_list import VideoCaptionList
from .team_list import TeamList
from .membership_list import MembershipList
from .site_list import SiteList
from .function_list import FunctionList
from .framework_list import FrameworkList
from .function_framework_list import FunctionFrameworkList
from .runtime_list import RuntimeList
from .deployment_list import DeploymentList
from .execution_list import ExecutionList
from .project_list import ProjectList
from .webhook_list import WebhookList
from .monitor_list import MonitorList
from .alert_list import AlertList
from .escalation_list import EscalationList
from .key_list import KeyList
from .country_list import CountryList
from .continent_list import ContinentList
from .language_list import LanguageList
from .currency_list import CurrencyList
from .phone_list import PhoneList
from .variable_list import VariableList
from .mock_number_list import MockNumberList
from .policy_list import PolicyList
from .email_template_list import EmailTemplateList
from .proxy_rule_list import ProxyRuleList
from .locale_code_list import LocaleCodeList
from .provider_list import ProviderList
from .message_list import MessageList
from .topic_list import TopicList
from .subscriber_list import SubscriberList
from .target_list import TargetList
from .transaction_list import TransactionList
from .migration_list import MigrationList
from .specification_list import SpecificationList
from .vectorsdb_collection_list import VectorsdbCollectionList
from .embedding_list import EmbeddingList
from .insight_list import InsightList
from .report_list import ReportList
from .database import Database
from .embedding import Embedding
from .collection import Collection
from .attribute_list import AttributeList
from .attribute_string import AttributeString
from .attribute_integer import AttributeInteger
from .attribute_bigint import AttributeBigint
from .attribute_float import AttributeFloat
from .attribute_boolean import AttributeBoolean
from .attribute_email import AttributeEmail
from .attribute_enum import AttributeEnum
from .attribute_ip import AttributeIp
from .attribute_url import AttributeUrl
from .attribute_datetime import AttributeDatetime
from .attribute_relationship import AttributeRelationship
from .attribute_point import AttributePoint
from .attribute_line import AttributeLine
from .attribute_polygon import AttributePolygon
from .attribute_varchar import AttributeVarchar
from .attribute_text import AttributeText
from .attribute_mediumtext import AttributeMediumtext
from .attribute_longtext import AttributeLongtext
from .vectorsdb_collection import VectorsdbCollection
from .attribute_object import AttributeObject
from .attribute_vector import AttributeVector
from .table import Table
from .column_list import ColumnList
from .column_string import ColumnString
from .column_integer import ColumnInteger
from .column_bigint import ColumnBigint
from .column_float import ColumnFloat
from .column_boolean import ColumnBoolean
from .column_email import ColumnEmail
from .column_enum import ColumnEnum
from .column_ip import ColumnIp
from .column_url import ColumnUrl
from .column_datetime import ColumnDatetime
from .column_relationship import ColumnRelationship
from .column_point import ColumnPoint
from .column_line import ColumnLine
from .column_polygon import ColumnPolygon
from .column_varchar import ColumnVarchar
from .column_text import ColumnText
from .column_mediumtext import ColumnMediumtext
from .column_longtext import ColumnLongtext
from .index import Index
from .column_index import ColumnIndex
from .row import Row
from .document import Document
from .presence import Presence
from .user import User
from .algo_md5 import AlgoMd5
from .algo_sha import AlgoSha
from .algo_phpass import AlgoPhpass
from .algo_bcrypt import AlgoBcrypt
from .algo_scrypt import AlgoScrypt
from .algo_scrypt_modified import AlgoScryptModified
from .algo_argon2 import AlgoArgon2
from .account import Account
from .preferences import Preferences
from .session import Session
from .device import Device
from .identity import Identity
from .token import Token
from .jwt import Jwt
from .locale import Locale
from .locale_code import LocaleCode
from .file import File
from .bucket import Bucket
from .resource_token import ResourceToken
from .team import Team
from .membership import Membership
from .site import Site
from .function import Function
from .runtime import Runtime
from .framework import Framework
from .framework_adapter import FrameworkAdapter
from .function_framework import FunctionFramework
from .deployment import Deployment
from .execution import Execution
from .project import Project
from .project_auth_method import ProjectAuthMethod
from .project_service import ProjectService
from .project_protocol import ProjectProtocol
from .webhook import Webhook
from .monitor import Monitor
from .alert import Alert
from .escalation_step import EscalationStep
from .escalation import Escalation
from .key import Key
from .ephemeral_key import EphemeralKey
from .mock_number import MockNumber
from .o_auth2_github import OAuth2Github
from .o_auth2_discord import OAuth2Discord
from .o_auth2_figma import OAuth2Figma
from .o_auth2_dropbox import OAuth2Dropbox
from .o_auth2_dailymotion import OAuth2Dailymotion
from .o_auth2_bitbucket import OAuth2Bitbucket
from .o_auth2_bitly import OAuth2Bitly
from .o_auth2_box import OAuth2Box
from .o_auth2_autodesk import OAuth2Autodesk
from .o_auth2_google import OAuth2Google
from .o_auth2_zoom import OAuth2Zoom
from .o_auth2_zoho import OAuth2Zoho
from .o_auth2_yandex import OAuth2Yandex
from .o_auth2_x import OAuth2X
from .o_auth2_word_press import OAuth2WordPress
from .o_auth2_webflow import OAuth2Webflow
from .o_auth2_twitch import OAuth2Twitch
from .o_auth2_stripe import OAuth2Stripe
from .o_auth2_spotify import OAuth2Spotify
from .o_auth2_slack import OAuth2Slack
from .o_auth2_podio import OAuth2Podio
from .o_auth2_notion import OAuth2Notion
from .o_auth2_salesforce import OAuth2Salesforce
from .o_auth2_yahoo import OAuth2Yahoo
from .o_auth2_cloudflare import OAuth2Cloudflare
from .o_auth2_hugging_face import OAuth2HuggingFace
from .o_auth2_instagram import OAuth2Instagram
from .o_auth2_patreon import OAuth2Patreon
from .o_auth2_strava import OAuth2Strava
from .o_auth2_vk import OAuth2VK
from .o_auth2_netlify import OAuth2Netlify
from .o_auth2_clerk import OAuth2Clerk
from .o_auth2_supabase import OAuth2Supabase
from .o_auth2_railway import OAuth2Railway
from .o_auth2_reddit import OAuth2Reddit
from .o_auth2_vercel import OAuth2Vercel
from .o_auth2_atlassian import OAuth2Atlassian
from .o_auth2_line import OAuth2Line
from .o_auth2_linear import OAuth2Linear
from .o_auth2_roblox import OAuth2Roblox
from .o_auth2_work_os import OAuth2WorkOS
from .o_auth2_linkedin import OAuth2Linkedin
from .o_auth2_disqus import OAuth2Disqus
from .o_auth2_amazon import OAuth2Amazon
from .o_auth2_etsy import OAuth2Etsy
from .o_auth2_facebook import OAuth2Facebook
from .o_auth2_tradeshift import OAuth2Tradeshift
from .o_auth2_paypal import OAuth2Paypal
from .o_auth2_gitlab import OAuth2Gitlab
from .o_auth2_appwrite import OAuth2Appwrite
from .o_auth2_authentik import OAuth2Authentik
from .o_auth2_auth0 import OAuth2Auth0
from .o_auth2_fusion_auth import OAuth2FusionAuth
from .o_auth2_keycloak import OAuth2Keycloak
from .o_auth2_oidc import OAuth2Oidc
from .o_auth2_okta import OAuth2Okta
from .o_auth2_kick import OAuth2Kick
from .o_auth2_vipps import OAuth2Vipps
from .o_auth2_apple import OAuth2Apple
from .o_auth2_microsoft import OAuth2Microsoft
from .o_auth2_resend import OAuth2Resend
from .o_auth2_bird import OAuth2Bird
from .o_auth2_tik_tok import OAuth2TikTok
from .o_auth2_kakao import OAuth2Kakao
from .o_auth2_naver import OAuth2Naver
from .o_auth2_provider_list import OAuth2ProviderList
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
from .policy_passkey import PolicyPasskey
from .policy_deny_aliased_email import PolicyDenyAliasedEmail
from .policy_deny_disposable_email import PolicyDenyDisposableEmail
from .policy_deny_free_email import PolicyDenyFreeEmail
from .policy_deny_corporate_email import PolicyDenyCorporateEmail
from .policy_deny_realtime_guests import PolicyDenyRealtimeGuests
from .policy_account_devices import PolicyAccountDevices
from .platform_web import PlatformWeb
from .platform_apple import PlatformApple
from .platform_android import PlatformAndroid
from .platform_windows import PlatformWindows
from .platform_linux import PlatformLinux
from .platform_list import PlatformList
from .variable import Variable
from .country import Country
from .continent import Continent
from .language import Language
from .currency import Currency
from .phone import Phone
from .metric import Metric
from .headers import Headers
from .specification import Specification
from .proxy_rule import ProxyRule
from .proxy_rule_record import ProxyRuleRecord
from .proxy_rule_record_region import ProxyRuleRecordRegion
from .email_template import EmailTemplate
from .mfa_challenge import MfaChallenge
from .mfa_challenge_secret import MfaChallengeSecret
from .token_secret import TokenSecret
from .qr_token import QrToken
from .qr_token_approval import QrTokenApproval
from .passkey import Passkey
from .passkey_challenge import PasskeyChallenge
from .passkey_list import PasskeyList
from .mfa_recovery_codes import MfaRecoveryCodes
from .mfa_type import MfaType
from .mfa_factors import MfaFactors
from .provider import Provider
from .message import Message
from .topic import Topic
from .transaction import Transaction
from .subscriber import Subscriber
from .target import Target
from .migration import Migration
from .insight import Insight
from .insight_cta import InsightCTA
from .report import Report
from .video import Video
from .video_codec import VideoCodec
from .video_profile import VideoProfile
from .video_rendition import VideoRendition
from .video_caption import VideoCaption
from .activity_event import ActivityEvent
from .runtime_log import RuntimeLog
from .additional_resource import AdditionalResource
from .analytics_annotation import AnalyticsAnnotation
from .analytics_goal import AnalyticsGoal
from .analytics_metric import AnalyticsMetric
from .analytics_metric_list import AnalyticsMetricList
from .analytics_property import AnalyticsProperty
from .backup_archive import BackupArchive
from .dedicated_database_backup import DedicatedDatabaseBackup
from .dedicated_database_backup_list import DedicatedDatabaseBackupList
from .dedicated_database_backup_storage import DedicatedDatabaseBackupStorage
from .billing_address import BillingAddress
from .billing_limits import BillingLimits
from .billing_plan import BillingPlan
from .billing_plan_addon import BillingPlanAddon
from .billing_plan_addon_details import BillingPlanAddonDetails
from .billing_plan_limits import BillingPlanLimits
from .billing_plan_dedicated_database_limits import BillingPlanDedicatedDatabaseLimits
from .billing_plan_supported_addons import BillingPlanSupportedAddons
from .block import Block
from .dedicated_database_branch import DedicatedDatabaseBranch
from .dedicated_database_branch_list import DedicatedDatabaseBranchList
from .database_migration import DatabaseMigration
from .dedicated_database import DedicatedDatabase
from .dedicated_database_execution import DedicatedDatabaseExecution
from .dedicated_database_execution_column import DedicatedDatabaseExecutionColumn
from .dedicated_database_restoration import DedicatedDatabaseRestoration
from .database_status import DatabaseStatus
from .dns_record import DnsRecord
from .sso_domain import SsoDomain
from .sso_domain_list import SsoDomainList
from .sso_provider import SsoProvider
from .sso_provider_list import SsoProviderList
from .domain import Domain
from .domain_price import DomainPrice
from .domain_privacy import DomainPrivacy
from .domain_transfer_status import DomainTransferStatus
from .dedicated_database_extensions import DedicatedDatabaseExtensions
from .dedicated_database_member import DedicatedDatabaseMember
from .dedicated_database_operation import DedicatedDatabaseOperation
from .dedicated_database_operation_list import DedicatedDatabaseOperationList
from .dedicated_database_replicas import DedicatedDatabaseReplicas
from .proxy_invalidation import ProxyInvalidation
from .organization import Organization
from .payment_method import PaymentMethod
from .dedicated_database_pitr_windows import DedicatedDatabasePITRWindows
from .backup_policy import BackupPolicy
from .policy_ai_data import PolicyAiData
from .dedicated_database_pooler import DedicatedDatabasePooler
from .postgres_extension import PostgresExtension
from .program import Program
from .environment import Environment
from .environment_list import EnvironmentList
from .sandbox import Sandbox
from .sandbox_execution import SandboxExecution
from .sandbox_file import SandboxFile
from .sandbox_process import SandboxProcess
from .sandbox_process_output import SandboxProcessOutput
from .sandbox_port import SandboxPort
from .backup_restoration import BackupRestoration
from .dedicated_database_restoration_list import DedicatedDatabaseRestorationList
from .dedicated_database_specification import DedicatedDatabaseSpecification
from .dedicated_database_specification_list import DedicatedDatabaseSpecificationList
from .database_status_connections import DatabaseStatusConnections
from .database_status_replica import DatabaseStatusReplica
from .database_status_volume import DatabaseStatusVolume
from .usage_app import UsageApp
from .usage_billing_plan import UsageBillingPlan
from .app import App
from .app_secret import AppSecret
from .app_secret_plaintext import AppSecretPlaintext
from .app_scope import AppScope
from .app_installation import AppInstallation
from .app_key import AppKey
from .oauth2_authorize import Oauth2Authorize
from .oauth2_approve import Oauth2Approve
from .oauth2_reject import Oauth2Reject
from .oauth2_grant import Oauth2Grant
from .oauth2_device_authorization import Oauth2DeviceAuthorization
from .oauth2_par import Oauth2PAR
from .oauth2_token import Oauth2Token
from .oauth2_introspection import Oauth2Introspection
from .oauth2_consent import Oauth2Consent
from .oauth2_consent_token import Oauth2ConsentToken
from .waf_rule_bypass import WafRuleBypass
from .waf_rule_deny import WafRuleDeny
from .waf_rule_challenge import WafRuleChallenge
from .waf_rule_rate_limit import WafRuleRateLimit
from .waf_rule_redirect import WafRuleRedirect
from .waf_rule_list import WafRuleList
from .oauth2_project import Oauth2Project
from .oauth2_organization import Oauth2Organization
from .oauth2_project_list import Oauth2ProjectList
from .oauth2_organization_list import Oauth2OrganizationList
from .oauth2_consent_list import Oauth2ConsentList
from .oauth2_consent_token_list import Oauth2ConsentTokenList
from .activity_event_list import ActivityEventList
from .runtime_log_list import RuntimeLogList
from .analytics_property_list import AnalyticsPropertyList
from .analytics_annotation_list import AnalyticsAnnotationList
from .analytics_goal_list import AnalyticsGoalList
from .backup_archive_list import BackupArchiveList
from .backup_policy_list import BackupPolicyList
from .backup_restoration_list import BackupRestorationList
from .sandbox_list import SandboxList
from .sandbox_file_list import SandboxFileList
from .sandbox_process_list import SandboxProcessList
from .sandbox_port_list import SandboxPortList
from .database_migration_list import DatabaseMigrationList
from .dedicated_database_list import DedicatedDatabaseList
from .dns_records_list import DnsRecordsList
from .domain_prices_list import DomainPricesList
from .domains_list import DomainsList
from .apps_list import AppsList
from .app_secret_list import AppSecretList
from .app_scope_list import AppScopeList
from .app_installation_list import AppInstallationList
from .app_key_list import AppKeyList

__all__ = [
    'AppwriteModel',
    'RowList',
    'DocumentList',
    'PresenceList',
    'TableList',
    'CollectionList',
    'DatabaseList',
    'IndexList',
    'ColumnIndexList',
    'UserList',
    'SessionList',
    'IdentityList',
    'FileList',
    'BucketList',
    'ResourceTokenList',
    'VideoList',
    'VideoCodecList',
    'VideoProfileList',
    'VideoRenditionList',
    'VideoCaptionList',
    'TeamList',
    'MembershipList',
    'SiteList',
    'FunctionList',
    'FrameworkList',
    'FunctionFrameworkList',
    'RuntimeList',
    'DeploymentList',
    'ExecutionList',
    'ProjectList',
    'WebhookList',
    'MonitorList',
    'AlertList',
    'EscalationList',
    'KeyList',
    'CountryList',
    'ContinentList',
    'LanguageList',
    'CurrencyList',
    'PhoneList',
    'VariableList',
    'MockNumberList',
    'PolicyList',
    'EmailTemplateList',
    'ProxyRuleList',
    'LocaleCodeList',
    'ProviderList',
    'MessageList',
    'TopicList',
    'SubscriberList',
    'TargetList',
    'TransactionList',
    'MigrationList',
    'SpecificationList',
    'VectorsdbCollectionList',
    'EmbeddingList',
    'InsightList',
    'ReportList',
    'Database',
    'Embedding',
    'Collection',
    'AttributeList',
    'AttributeString',
    'AttributeInteger',
    'AttributeBigint',
    'AttributeFloat',
    'AttributeBoolean',
    'AttributeEmail',
    'AttributeEnum',
    'AttributeIp',
    'AttributeUrl',
    'AttributeDatetime',
    'AttributeRelationship',
    'AttributePoint',
    'AttributeLine',
    'AttributePolygon',
    'AttributeVarchar',
    'AttributeText',
    'AttributeMediumtext',
    'AttributeLongtext',
    'VectorsdbCollection',
    'AttributeObject',
    'AttributeVector',
    'Table',
    'ColumnList',
    'ColumnString',
    'ColumnInteger',
    'ColumnBigint',
    'ColumnFloat',
    'ColumnBoolean',
    'ColumnEmail',
    'ColumnEnum',
    'ColumnIp',
    'ColumnUrl',
    'ColumnDatetime',
    'ColumnRelationship',
    'ColumnPoint',
    'ColumnLine',
    'ColumnPolygon',
    'ColumnVarchar',
    'ColumnText',
    'ColumnMediumtext',
    'ColumnLongtext',
    'Index',
    'ColumnIndex',
    'Row',
    'Document',
    'Presence',
    'User',
    'AlgoMd5',
    'AlgoSha',
    'AlgoPhpass',
    'AlgoBcrypt',
    'AlgoScrypt',
    'AlgoScryptModified',
    'AlgoArgon2',
    'Account',
    'Preferences',
    'Session',
    'Device',
    'Identity',
    'Token',
    'Jwt',
    'Locale',
    'LocaleCode',
    'File',
    'Bucket',
    'ResourceToken',
    'Team',
    'Membership',
    'Site',
    'Function',
    'Runtime',
    'Framework',
    'FrameworkAdapter',
    'FunctionFramework',
    'Deployment',
    'Execution',
    'Project',
    'ProjectAuthMethod',
    'ProjectService',
    'ProjectProtocol',
    'Webhook',
    'Monitor',
    'Alert',
    'EscalationStep',
    'Escalation',
    'Key',
    'EphemeralKey',
    'MockNumber',
    'OAuth2Github',
    'OAuth2Discord',
    'OAuth2Figma',
    'OAuth2Dropbox',
    'OAuth2Dailymotion',
    'OAuth2Bitbucket',
    'OAuth2Bitly',
    'OAuth2Box',
    'OAuth2Autodesk',
    'OAuth2Google',
    'OAuth2Zoom',
    'OAuth2Zoho',
    'OAuth2Yandex',
    'OAuth2X',
    'OAuth2WordPress',
    'OAuth2Webflow',
    'OAuth2Twitch',
    'OAuth2Stripe',
    'OAuth2Spotify',
    'OAuth2Slack',
    'OAuth2Podio',
    'OAuth2Notion',
    'OAuth2Salesforce',
    'OAuth2Yahoo',
    'OAuth2Cloudflare',
    'OAuth2HuggingFace',
    'OAuth2Instagram',
    'OAuth2Patreon',
    'OAuth2Strava',
    'OAuth2VK',
    'OAuth2Netlify',
    'OAuth2Clerk',
    'OAuth2Supabase',
    'OAuth2Railway',
    'OAuth2Reddit',
    'OAuth2Vercel',
    'OAuth2Atlassian',
    'OAuth2Line',
    'OAuth2Linear',
    'OAuth2Roblox',
    'OAuth2WorkOS',
    'OAuth2Linkedin',
    'OAuth2Disqus',
    'OAuth2Amazon',
    'OAuth2Etsy',
    'OAuth2Facebook',
    'OAuth2Tradeshift',
    'OAuth2Paypal',
    'OAuth2Gitlab',
    'OAuth2Appwrite',
    'OAuth2Authentik',
    'OAuth2Auth0',
    'OAuth2FusionAuth',
    'OAuth2Keycloak',
    'OAuth2Oidc',
    'OAuth2Okta',
    'OAuth2Kick',
    'OAuth2Vipps',
    'OAuth2Apple',
    'OAuth2Microsoft',
    'OAuth2Resend',
    'OAuth2Bird',
    'OAuth2TikTok',
    'OAuth2Kakao',
    'OAuth2Naver',
    'OAuth2ProviderList',
    'PolicyPasswordDictionary',
    'PolicyPasswordHistory',
    'PolicyPasswordStrength',
    'PolicyPasswordPersonalData',
    'PolicyPasswordPwned',
    'PolicyPasswordRotation',
    'PolicySessionAlert',
    'PolicySessionDuration',
    'PolicySessionInvalidation',
    'PolicySessionLimit',
    'PolicyUserLimit',
    'PolicyMembershipPrivacy',
    'PolicyMfaFactors',
    'PolicyPasskey',
    'PolicyDenyAliasedEmail',
    'PolicyDenyDisposableEmail',
    'PolicyDenyFreeEmail',
    'PolicyDenyCorporateEmail',
    'PolicyDenyRealtimeGuests',
    'PolicyAccountDevices',
    'PlatformWeb',
    'PlatformApple',
    'PlatformAndroid',
    'PlatformWindows',
    'PlatformLinux',
    'PlatformList',
    'Variable',
    'Country',
    'Continent',
    'Language',
    'Currency',
    'Phone',
    'Metric',
    'Headers',
    'Specification',
    'ProxyRule',
    'ProxyRuleRecord',
    'ProxyRuleRecordRegion',
    'EmailTemplate',
    'MfaChallenge',
    'MfaChallengeSecret',
    'TokenSecret',
    'QrToken',
    'QrTokenApproval',
    'Passkey',
    'PasskeyChallenge',
    'PasskeyList',
    'MfaRecoveryCodes',
    'MfaType',
    'MfaFactors',
    'Provider',
    'Message',
    'Topic',
    'Transaction',
    'Subscriber',
    'Target',
    'Migration',
    'Insight',
    'InsightCTA',
    'Report',
    'Video',
    'VideoCodec',
    'VideoProfile',
    'VideoRendition',
    'VideoCaption',
    'ActivityEvent',
    'RuntimeLog',
    'AdditionalResource',
    'AnalyticsAnnotation',
    'AnalyticsGoal',
    'AnalyticsMetric',
    'AnalyticsMetricList',
    'AnalyticsProperty',
    'BackupArchive',
    'DedicatedDatabaseBackup',
    'DedicatedDatabaseBackupList',
    'DedicatedDatabaseBackupStorage',
    'BillingAddress',
    'BillingLimits',
    'BillingPlan',
    'BillingPlanAddon',
    'BillingPlanAddonDetails',
    'BillingPlanLimits',
    'BillingPlanDedicatedDatabaseLimits',
    'BillingPlanSupportedAddons',
    'Block',
    'DedicatedDatabaseBranch',
    'DedicatedDatabaseBranchList',
    'DatabaseMigration',
    'DedicatedDatabase',
    'DedicatedDatabaseExecution',
    'DedicatedDatabaseExecutionColumn',
    'DedicatedDatabaseRestoration',
    'DatabaseStatus',
    'DnsRecord',
    'SsoDomain',
    'SsoDomainList',
    'SsoProvider',
    'SsoProviderList',
    'Domain',
    'DomainPrice',
    'DomainPrivacy',
    'DomainTransferStatus',
    'DedicatedDatabaseExtensions',
    'DedicatedDatabaseMember',
    'DedicatedDatabaseOperation',
    'DedicatedDatabaseOperationList',
    'DedicatedDatabaseReplicas',
    'ProxyInvalidation',
    'Organization',
    'PaymentMethod',
    'DedicatedDatabasePITRWindows',
    'BackupPolicy',
    'PolicyAiData',
    'DedicatedDatabasePooler',
    'PostgresExtension',
    'Program',
    'Environment',
    'EnvironmentList',
    'Sandbox',
    'SandboxExecution',
    'SandboxFile',
    'SandboxProcess',
    'SandboxProcessOutput',
    'SandboxPort',
    'BackupRestoration',
    'DedicatedDatabaseRestorationList',
    'DedicatedDatabaseSpecification',
    'DedicatedDatabaseSpecificationList',
    'DatabaseStatusConnections',
    'DatabaseStatusReplica',
    'DatabaseStatusVolume',
    'UsageApp',
    'UsageBillingPlan',
    'App',
    'AppSecret',
    'AppSecretPlaintext',
    'AppScope',
    'AppInstallation',
    'AppKey',
    'Oauth2Authorize',
    'Oauth2Approve',
    'Oauth2Reject',
    'Oauth2Grant',
    'Oauth2DeviceAuthorization',
    'Oauth2PAR',
    'Oauth2Token',
    'Oauth2Introspection',
    'Oauth2Consent',
    'Oauth2ConsentToken',
    'WafRuleBypass',
    'WafRuleDeny',
    'WafRuleChallenge',
    'WafRuleRateLimit',
    'WafRuleRedirect',
    'WafRuleList',
    'Oauth2Project',
    'Oauth2Organization',
    'Oauth2ProjectList',
    'Oauth2OrganizationList',
    'Oauth2ConsentList',
    'Oauth2ConsentTokenList',
    'ActivityEventList',
    'RuntimeLogList',
    'AnalyticsPropertyList',
    'AnalyticsAnnotationList',
    'AnalyticsGoalList',
    'BackupArchiveList',
    'BackupPolicyList',
    'BackupRestorationList',
    'SandboxList',
    'SandboxFileList',
    'SandboxProcessList',
    'SandboxPortList',
    'DatabaseMigrationList',
    'DedicatedDatabaseList',
    'DnsRecordsList',
    'DomainPricesList',
    'DomainsList',
    'AppsList',
    'AppSecretList',
    'AppScopeList',
    'AppInstallationList',
    'AppKeyList',
]
