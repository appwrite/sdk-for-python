```python
from appwrite.client import Client
from appwrite.services.analytics import Analytics
from appwrite.models import AnalyticsGoal
from appwrite.enums.analytics_goal_type import AnalyticsGoalType

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID
client.set_key('<YOUR_API_KEY>') # Your secret API key

analytics = Analytics(client)

result: AnalyticsGoal = analytics.update_goal(
    property_id = '<PROPERTY_ID>',
    goal_id = '<GOAL_ID>',
    name = '<NAME>', # optional
    type = AnalyticsGoalType.EVENT, # optional
    event_name = '<EVENT_NAME>', # optional
    page_path = '<PAGE_PATH>', # optional
    queries = [] # optional
)

print(result.model_dump())
```
