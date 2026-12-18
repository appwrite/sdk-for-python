```python
from appwrite.client import Client
from appwrite.services.sandboxes import Sandboxes
from appwrite.models import SandboxProcessOutput

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

sandboxes = Sandboxes(client)

result: SandboxProcessOutput = sandboxes.get_process_output(
    sandbox_id = '<SANDBOX_ID>',
    process_id = '<PROCESS_ID>',
    offset = 0, # optional
    wait = 0 # optional
)

print(result.model_dump())
```
