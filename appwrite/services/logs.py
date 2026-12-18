from ..service import Service
from urllib.parse import quote
from typing import Any, Dict, List, Optional, Union
from ..exception import AppwriteException
from appwrite.utils.deprecated import deprecated
from ..models.runtime_log_list import RuntimeLogList
from ..models.runtime_log import RuntimeLog


class Logs(Service):

    def __init__(self, client) -> None:
        super(Logs, self).__init__(client)

    def list(
        self,
        resource_type: Optional[str] = None,
        resource_id: Optional[str] = None,
        queries: Optional[List[str]] = None,
        total: Optional[bool] = None,
    ) -> RuntimeLogList:
        """
        List the log lines a resource wrote to stdout and stderr, newest first. Leave out resourceType and resourceId to list every resource in the project. Each row is stamped with the region that served it. Results are limited to your plan's log retention.

        Parameters
        ----------
        resource_type : Optional[str]
            Type of the resource that wrote the logs. Leave out, together with resourceId, to list logs from every resource in the project.
        resource_id : Optional[str]
            ID of the resource that wrote the logs. Leave out, together with resourceType, to list logs from every resource in the project.
        queries : Optional[List[str]]
            Array of query strings generated using the Query class provided by the SDK. [Learn more about queries](https://appwrite.io/docs/databases#querying-documents). Maximum of 100 queries are allowed, each 4096 characters long. Functions and sites require a deploymentId equal filter. You may also filter on region, stream and timestamp, and on resourceType and resourceId when listing the whole project.
        total : Optional[bool]
            When set to false, the total count returned will be 0 and will not be calculated.
        Returns
        -------
        RuntimeLogList
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/logs'
        api_params = {}
        if resource_type is not None:
            api_params['resourceType'] = self._normalize_value(resource_type)
        if resource_id is not None:
            api_params['resourceId'] = self._normalize_value(resource_id)
        if queries is not None:
            api_params['queries'] = self._normalize_value(queries)
        if total is not None:
            api_params['total'] = self._normalize_value(total)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=RuntimeLogList)

    def get(
        self,
        log_id: str,
        resource_type: str,
        resource_id: str,
    ) -> RuntimeLog:
        """
        Get a log line by its unique ID. The log must belong to the given resource and fall within your plan's log retention.

        Parameters
        ----------
        log_id : str
            Log ID.
        resource_type : str
            Type of the resource that wrote the log.
        resource_id : str
            ID of the resource that wrote the log.
        Returns
        -------
        RuntimeLog
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/logs/{logId}'
        api_params = {}
        if log_id is None or log_id == '':
            raise AppwriteException('Missing required parameter: "log_id"')
        if resource_type is None:
            raise AppwriteException('Missing required parameter: "resource_type"')
        if resource_id is None:
            raise AppwriteException('Missing required parameter: "resource_id"')
        api_path = api_path.replace('{logId}', self._encode_path(log_id))
        api_params['resourceType'] = self._normalize_value(resource_type)
        api_params['resourceId'] = self._normalize_value(resource_id)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=RuntimeLog)
