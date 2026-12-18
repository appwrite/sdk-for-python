```python
from appwrite.client import Client
from appwrite.services.sandboxes import Sandboxes
from appwrite.models import SandboxPort

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

sandboxes = Sandboxes(client)

result: SandboxPort = sandboxes.create_port(
    sandbox_id = '<SANDBOX_ID>',
    port = 1
)

print(result.model_dump())
```
