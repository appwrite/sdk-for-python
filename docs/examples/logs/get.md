```python
from appwrite.client import Client
from appwrite.services.logs import Logs
from appwrite.models import RuntimeLog

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

logs = Logs(client)

result: RuntimeLog = logs.get(
    log_id = '<LOG_ID>',
    resource_type = 'functions',
    resource_id = '<RESOURCE_ID>'
)

print(result.model_dump())
```
