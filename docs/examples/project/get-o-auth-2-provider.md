```python
from appwrite.client import Client
from appwrite.services.project import Project
from appwrite.models import OAuth2Github
from appwrite.models import OAuth2Discord
from appwrite.models import OAuth2Figma
from appwrite.models import OAuth2Dropbox
from appwrite.models import OAuth2Dailymotion
from appwrite.models import OAuth2Bitbucket
from appwrite.models import OAuth2Bitly
from appwrite.models import OAuth2Box
from appwrite.models import OAuth2Autodesk
from appwrite.models import OAuth2Google
from appwrite.models import OAuth2Zoom
from appwrite.models import OAuth2Zoho
from appwrite.models import OAuth2Yandex
from appwrite.models import OAuth2X
from appwrite.models import OAuth2WordPress
from appwrite.models import OAuth2Webflow
from appwrite.models import OAuth2Twitch
from appwrite.models import OAuth2Stripe
from appwrite.models import OAuth2Spotify
from appwrite.models import OAuth2Slack
from appwrite.models import OAuth2Podio
from appwrite.models import OAuth2Notion
from appwrite.models import OAuth2Salesforce
from appwrite.models import OAuth2Yahoo
from appwrite.models import OAuth2HuggingFace
from appwrite.models import OAuth2Instagram
from appwrite.models import OAuth2Patreon
from appwrite.models import OAuth2Strava
from appwrite.models import OAuth2VK
from appwrite.models import OAuth2Netlify
from appwrite.models import OAuth2Clerk
from appwrite.models import OAuth2Supabase
from appwrite.models import OAuth2Railway
from appwrite.models import OAuth2Reddit
from appwrite.models import OAuth2Vercel
from appwrite.models import OAuth2Atlassian
from appwrite.models import OAuth2Line
from appwrite.models import OAuth2Linear
from appwrite.models import OAuth2Roblox
from appwrite.models import OAuth2WorkOS
from appwrite.models import OAuth2Resend
from appwrite.models import OAuth2Bird
from appwrite.models import OAuth2Cloudflare
from appwrite.models import OAuth2Linkedin
from appwrite.models import OAuth2Disqus
from appwrite.models import OAuth2Amazon
from appwrite.models import OAuth2Etsy
from appwrite.models import OAuth2Facebook
from appwrite.models import OAuth2Tradeshift
from appwrite.models import OAuth2Paypal
from appwrite.models import OAuth2Gitlab
from appwrite.models import OAuth2Authentik
from appwrite.models import OAuth2Auth0
from appwrite.models import OAuth2FusionAuth
from appwrite.models import OAuth2Keycloak
from appwrite.models import OAuth2Oidc
from appwrite.models import OAuth2Apple
from appwrite.models import OAuth2Okta
from appwrite.models import OAuth2Kick
from appwrite.models import OAuth2Microsoft
from appwrite.models import OAuth2TikTok
from appwrite.models import OAuth2Kakao
from appwrite.models import OAuth2Naver
from appwrite.models import OAuth2Vipps
from typing import Union
from appwrite.enums.project_o_auth_provider_id import ProjectOAuthProviderId

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

project = Project(client)

result: Union[OAuth2Github, OAuth2Discord, OAuth2Figma, OAuth2Dropbox, OAuth2Dailymotion, OAuth2Bitbucket, OAuth2Bitly, OAuth2Box, OAuth2Autodesk, OAuth2Google, OAuth2Zoom, OAuth2Zoho, OAuth2Yandex, OAuth2X, OAuth2WordPress, OAuth2Webflow, OAuth2Twitch, OAuth2Stripe, OAuth2Spotify, OAuth2Slack, OAuth2Podio, OAuth2Notion, OAuth2Salesforce, OAuth2Yahoo, OAuth2HuggingFace, OAuth2Instagram, OAuth2Patreon, OAuth2Strava, OAuth2VK, OAuth2Netlify, OAuth2Clerk, OAuth2Supabase, OAuth2Railway, OAuth2Reddit, OAuth2Vercel, OAuth2Atlassian, OAuth2Line, OAuth2Linear, OAuth2Roblox, OAuth2WorkOS, OAuth2Resend, OAuth2Bird, OAuth2Cloudflare, OAuth2Linkedin, OAuth2Disqus, OAuth2Amazon, OAuth2Etsy, OAuth2Facebook, OAuth2Tradeshift, OAuth2Paypal, OAuth2Gitlab, OAuth2Authentik, OAuth2Auth0, OAuth2FusionAuth, OAuth2Keycloak, OAuth2Oidc, OAuth2Apple, OAuth2Okta, OAuth2Kick, OAuth2Microsoft, OAuth2TikTok, OAuth2Kakao, OAuth2Naver, OAuth2Vipps] = project.get_o_auth2_provider(
    provider_id = ProjectOAuthProviderId.AMAZON
)

print(result.model_dump())
```
