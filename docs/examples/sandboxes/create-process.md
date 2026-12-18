```python
from appwrite.client import Client
from appwrite.services.sandboxes import Sandboxes
from appwrite.models import SandboxProcess

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

sandboxes = Sandboxes(client)

result: SandboxProcess = sandboxes.create_process(
    sandbox_id = '<SANDBOX_ID>',
    command = '<COMMAND>', # optional
    pty = False, # optional
    cols = 1, # optional
    rows = 1 # optional
)

print(result.model_dump())
```
