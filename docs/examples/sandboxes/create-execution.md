```python
from appwrite.client import Client
from appwrite.services.sandboxes import Sandboxes
from appwrite.models import SandboxExecution

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

sandboxes = Sandboxes(client)

result: SandboxExecution = sandboxes.create_execution(
    sandbox_id = '<SANDBOX_ID>',
    command = '<COMMAND>',
    timeout = 1 # optional
)

print(result.model_dump())
```
