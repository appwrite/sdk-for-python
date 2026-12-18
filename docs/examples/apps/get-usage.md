```python
from appwrite.client import Client
from appwrite.services.apps import Apps
from appwrite.models import UsageApp
from appwrite.enums.usage_range import UsageRange

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_session('') # The user session to authenticate with

apps = Apps(client)

result: UsageApp = apps.get_usage(
    app_id = '<APP_ID>',
    range = UsageRange.TWENTY_FOUR_HOURS # optional
)

print(result.model_dump())
```
