```python
from appwrite.client import Client
from appwrite.services.mysql import Mysql
from appwrite.models import DedicatedDatabasePooler

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

mysql = Mysql(client)

result: DedicatedDatabasePooler = mysql.update_pooler(
    database_id = '<DATABASE_ID>',
    mode = 'transaction', # optional
    max_connections = 10, # optional
    default_pool_size = 1, # optional
    read_write_splitting = False # optional
)

print(result.model_dump())
```
