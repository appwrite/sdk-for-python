```python
from appwrite.client import Client
from appwrite.services.databases import Databases
from appwrite.models import DocumentList
from appwrite.query import Query

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

databases = Databases(client)

result: DocumentList = databases.delete_documents(
    database_id = '<DATABASE_ID>',
    collection_id = '<COLLECTION_ID>',
    queries = [
        Query.equal('$id', '<DOCUMENT_ID>')
    ], # optional
    transaction_id = '<TRANSACTION_ID>' # optional
)

print(result.model_dump())
```
