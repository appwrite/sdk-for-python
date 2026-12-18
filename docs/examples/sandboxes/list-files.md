```python
from appwrite.client import Client
from appwrite.services.sandboxes import Sandboxes
from appwrite.models import SandboxFileList

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

sandboxes = Sandboxes(client)

result: SandboxFileList = sandboxes.list_files(
    sandbox_id = '<SANDBOX_ID>',
    path = '<PATH>' # optional
)

print(result.model_dump())
```
