import json
import re
import requests_mock
import unittest
from urllib.parse import parse_qs, unquote, urlsplit

from appwrite.client import Client
from appwrite.input_file import InputFile
from appwrite.models import *
from appwrite.services.logs import Logs


class LogsServiceTest(unittest.TestCase):

    def setUp(self):
        self.client = Client()
        self.logs = Logs(self.client)

    @requests_mock.Mocker()
    def test_list(self, m):
        data = {
            "total": 5.0,
            "logs": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.logs.list(
            resource_type='functions',
            resource_id='<RESOURCE_ID>',
            queries=[],
            total=False,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/logs',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'resourceType': ['functions'],
                'resourceId': ['<RESOURCE_ID>'],
                'total': ['false'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_get(self, m):
        data = {
            "$id": "5e5ea5c16897e",
            "resourceType": "functions",
            "resourceId": "610fc2f985ee0",
            "resourceInternalId": "42",
            "deploymentId": "610fc2f985ee0",
            "region": "fra",
            "timestamp": "2020-10-15T06:38:00.000+00:00",
            "stream": "stdout",
            "message": "Listening on port 3000",
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.logs.get(
            '<LOG_ID>',
            'functions',
            '<RESOURCE_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/logs/<LOG_ID>',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'resourceType': ['functions'],
                'resourceId': ['<RESOURCE_ID>'],
            },
        )
        self.assertEqual(response.to_dict(), data)
