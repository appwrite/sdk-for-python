```python
from appwrite.client import Client
from appwrite.services.account import Account
from appwrite.models import QrToken
from appwrite.enums.qr_token_status import QRTokenStatus

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_session('') # The user session to authenticate with

account = Account(client)

result: QrToken = account.update_qr_token_status(
    token_id = '<TOKEN_ID>',
    status = QRTokenStatus.APPROVED
)

print(result.model_dump())
```
