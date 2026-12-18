```python
from appwrite.client import Client
from appwrite.services.teams import Teams
from appwrite.models import SsoProvider

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

teams = Teams(client)

result: SsoProvider = teams.update_oidc_sso_provider(
    team_id = '<TEAM_ID>',
    provider_id = '<PROVIDER_ID>',
    name = '<NAME>',
    roles = [],
    client_id = '<CLIENT_ID>',
    client_secret = '<CLIENT_SECRET>', # optional
    well_known_url = None, # optional
    authorization_url = None, # optional
    token_url = None, # optional
    user_info_url = None, # optional
    enabled = False # optional
)

print(result.model_dump())
```
