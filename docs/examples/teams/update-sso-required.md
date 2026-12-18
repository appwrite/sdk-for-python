```python
from appwrite.client import Client
from appwrite.services.teams import Teams
from appwrite.models import Team

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

teams = Teams(client)

result: Team = teams.update_sso_required(
    team_id = '<TEAM_ID>',
    required = False
)

print(result.model_dump())
```
