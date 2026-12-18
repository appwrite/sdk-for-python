```python
from appwrite.client import Client
from appwrite.services.teams import Teams
from appwrite.models import SsoDomainList

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

teams = Teams(client)

result: SsoDomainList = teams.list_sso_domains(
    team_id = '<TEAM_ID>',
    queries = [], # optional
    total = False # optional
)

print(result.model_dump())
```
