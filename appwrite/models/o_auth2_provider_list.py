from typing import Any, Dict, List, Optional, Union, cast
from pydantic import Field, PrivateAttr, model_validator

from .base_model import AppwriteModel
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
from .o_auth2_apple import OAuth2Apple
from .o_auth2_okta import OAuth2Okta
from .o_auth2_kick import OAuth2Kick
from .o_auth2_microsoft import OAuth2Microsoft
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
from .o_auth2_resend import OAuth2Resend
from .o_auth2_bird import OAuth2Bird
from .o_auth2_cloudflare import OAuth2Cloudflare
from .o_auth2_tik_tok import OAuth2TikTok
from .o_auth2_kakao import OAuth2Kakao
from .o_auth2_naver import OAuth2Naver
from .o_auth2_vipps import OAuth2Vipps


class OAuth2ProviderList(AppwriteModel):
    """
    OAuth2 Providers List

    Attributes
    ----------
    total : float
        Total number of OAuth2 providers in the given project.
    providers : List[Union[OAuth2Github, OAuth2Discord, OAuth2Figma, OAuth2Dropbox, OAuth2Dailymotion, OAuth2Bitbucket, OAuth2Bitly, OAuth2Box, OAuth2Autodesk, OAuth2Google, OAuth2Zoom, OAuth2Zoho, OAuth2Yandex, OAuth2X, OAuth2WordPress, OAuth2Webflow, OAuth2Twitch, OAuth2Stripe, OAuth2Spotify, OAuth2Slack, OAuth2Podio, OAuth2Notion, OAuth2Salesforce, OAuth2Yahoo, OAuth2Linkedin, OAuth2Disqus, OAuth2Amazon, OAuth2Etsy, OAuth2Facebook, OAuth2Tradeshift, OAuth2Paypal, OAuth2Gitlab, OAuth2Appwrite, OAuth2Authentik, OAuth2Auth0, OAuth2FusionAuth, OAuth2Keycloak, OAuth2Oidc, OAuth2Apple, OAuth2Okta, OAuth2Kick, OAuth2Microsoft, OAuth2HuggingFace, OAuth2Instagram, OAuth2Patreon, OAuth2Strava, OAuth2VK, OAuth2Netlify, OAuth2Clerk, OAuth2Supabase, OAuth2Railway, OAuth2Reddit, OAuth2Vercel, OAuth2Atlassian, OAuth2Line, OAuth2Linear, OAuth2Roblox, OAuth2WorkOS, OAuth2Resend, OAuth2Bird, OAuth2Cloudflare, OAuth2TikTok, OAuth2Kakao, OAuth2Naver, OAuth2Vipps]]
        List of OAuth2 providers.
    """

    total: float = Field(..., alias='total')
    providers: List[
        Union[
            OAuth2Github,
            OAuth2Discord,
            OAuth2Figma,
            OAuth2Dropbox,
            OAuth2Dailymotion,
            OAuth2Bitbucket,
            OAuth2Bitly,
            OAuth2Box,
            OAuth2Autodesk,
            OAuth2Google,
            OAuth2Zoom,
            OAuth2Zoho,
            OAuth2Yandex,
            OAuth2X,
            OAuth2WordPress,
            OAuth2Webflow,
            OAuth2Twitch,
            OAuth2Stripe,
            OAuth2Spotify,
            OAuth2Slack,
            OAuth2Podio,
            OAuth2Notion,
            OAuth2Salesforce,
            OAuth2Yahoo,
            OAuth2Linkedin,
            OAuth2Disqus,
            OAuth2Amazon,
            OAuth2Etsy,
            OAuth2Facebook,
            OAuth2Tradeshift,
            OAuth2Paypal,
            OAuth2Gitlab,
            OAuth2Appwrite,
            OAuth2Authentik,
            OAuth2Auth0,
            OAuth2FusionAuth,
            OAuth2Keycloak,
            OAuth2Oidc,
            OAuth2Apple,
            OAuth2Okta,
            OAuth2Kick,
            OAuth2Microsoft,
            OAuth2HuggingFace,
            OAuth2Instagram,
            OAuth2Patreon,
            OAuth2Strava,
            OAuth2VK,
            OAuth2Netlify,
            OAuth2Clerk,
            OAuth2Supabase,
            OAuth2Railway,
            OAuth2Reddit,
            OAuth2Vercel,
            OAuth2Atlassian,
            OAuth2Line,
            OAuth2Linear,
            OAuth2Roblox,
            OAuth2WorkOS,
            OAuth2Resend,
            OAuth2Bird,
            OAuth2Cloudflare,
            OAuth2TikTok,
            OAuth2Kakao,
            OAuth2Naver,
            OAuth2Vipps,
        ]
    ] = Field(..., alias='providers')

    @model_validator(mode='before')
    @classmethod
    def _apply_defaults(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = dict(data)
        if 'total' not in data:
            data['total'] = 0
        if 'providers' not in data:
            data['providers'] = []
        return data
