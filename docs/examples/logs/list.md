```python
from appwrite.client import Client
from appwrite.services.logs import Logs
from appwrite.models import RuntimeLogList

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

logs = Logs(client)

result: RuntimeLogList = logs.list(
    resource_type = 'functions', # optional
    resource_id = '<RESOURCE_ID>', # optional
    queries = [], # optional
    total = False # optional
)

print(result.model_dump())
```
