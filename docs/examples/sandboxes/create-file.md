```python
from appwrite.client import Client
from appwrite.services.sandboxes import Sandboxes
from appwrite.input_file import InputFile
from appwrite.models import SandboxFile

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

sandboxes = Sandboxes(client)

result: SandboxFile = sandboxes.create_file(
    sandbox_id = '<SANDBOX_ID>',
    path = '<PATH>',
    file = InputFile.from_path('file.png')
)

print(result.model_dump())
```
