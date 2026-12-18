import json
import re
import requests_mock
import unittest
from urllib.parse import parse_qs, unquote, urlsplit

from appwrite.client import Client
from appwrite.input_file import InputFile
from appwrite.models import *
from appwrite.services.sandboxes import Sandboxes


class SandboxesServiceTest(unittest.TestCase):

    def setUp(self):
        self.client = Client()
        self.sandboxes = Sandboxes(self.client)

    @requests_mock.Mocker()
    def test_list(self, m):
        data = {
            "total": 5.0,
            "sandboxes": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.list(
            queries=[],
            total=False,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'total': ['false'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_create(self, m):
        data = {
            "$id": "5e5ea5c16897e",
            "$createdAt": "2020-10-15T06:38:00.000+00:00",
            "$updatedAt": "2020-10-15T06:38:00.000+00:00",
            "image": "universal",
            "specification": "s-1vcpu-1gb",
            "status": "ready",
            "url": "https://s-9f3c1a04b7e28d65f1024c8ba3e7d95f.sandboxes.appwrite.network",
            "timeout": 300.0,
            "idleTimeout": 900.0,
            "storage": 48211968.0,
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'POST',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.create(
            '<SANDBOX_ID>',
            specification='specification',
            timeout=1,
            idle_timeout=1,
            variables={},
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'sandboxId': '<SANDBOX_ID>',
                'specification': 'specification',
                'timeout': 1,
                'idleTimeout': 1,
                'variables': {},
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_get(self, m):
        data = {
            "$id": "5e5ea5c16897e",
            "$createdAt": "2020-10-15T06:38:00.000+00:00",
            "$updatedAt": "2020-10-15T06:38:00.000+00:00",
            "image": "universal",
            "specification": "s-1vcpu-1gb",
            "status": "ready",
            "url": "https://s-9f3c1a04b7e28d65f1024c8ba3e7d95f.sandboxes.appwrite.network",
            "timeout": 300.0,
            "idleTimeout": 900.0,
            "storage": 48211968.0,
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.get(
            '<SANDBOX_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_delete(self, m):
        data = ''
        headers = {'Content-Type': 'application/json'}
        m.request(
            'DELETE',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.delete(
            '<SANDBOX_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(sent, {})
        self.assertEqual(response, data)

    @requests_mock.Mocker()
    def test_create_execution(self, m):
        data = {
            "exitCode": 0.0,
            "stdout": "hello\n",
            "stderr": "",
            "truncated": True,
            "duration": 0.042,
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'POST',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.create_execution(
            '<SANDBOX_ID>',
            '<COMMAND>',
            timeout=1,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/executions',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'command': '<COMMAND>',
                'timeout': 1,
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_list_files(self, m):
        data = {
            "total": 5.0,
            "files": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.list_files(
            '<SANDBOX_ID>',
            path='<PATH>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/files',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'path': ['<PATH>'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_create_file(self, m):
        data = {
            "name": "index.js",
            "type": "file",
            "size": 1024.0,
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'POST',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.create_file(
            '<SANDBOX_ID>',
            '<PATH>',
            InputFile.from_bytes(bytearray(), "example.file"),
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/files',
        )
        sent = dict(
            re.findall(
                r'form-data; name="([^"\[]+)[^\r\n]*\r\n(?:[^\r\n]+\r\n)*\r\n(.*?)\r\n--',
                request.body.decode('latin-1'),
                re.S,
            )
        )
        self.assertEqual(
            sent,
            {
                'path': '<PATH>',
                'file': '',
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_delete_file(self, m):
        data = ''
        headers = {'Content-Type': 'application/json'}
        m.request(
            'DELETE',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.delete_file(
            '<SANDBOX_ID>',
            '<PATH>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/files',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'path': '<PATH>',
            },
        )
        self.assertEqual(response, data)

    @requests_mock.Mocker()
    def test_get_file_download(self, m):
        data = bytearray()
        headers = {'Content-Type': 'application/octet-stream'}
        m.request(
            'GET',
            requests_mock.ANY,
            body=data,
            headers=headers,
        )
        response = self.sandboxes.get_file_download(
            '<SANDBOX_ID>',
            '<PATH>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/files/download',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'path': ['<PATH>'],
            },
        )
        self.assertEqual(response, data)

    @requests_mock.Mocker()
    def test_create_fork(self, m):
        data = {
            "$id": "5e5ea5c16897e",
            "$createdAt": "2020-10-15T06:38:00.000+00:00",
            "$updatedAt": "2020-10-15T06:38:00.000+00:00",
            "image": "universal",
            "specification": "s-1vcpu-1gb",
            "status": "ready",
            "url": "https://s-9f3c1a04b7e28d65f1024c8ba3e7d95f.sandboxes.appwrite.network",
            "timeout": 300.0,
            "idleTimeout": 900.0,
            "storage": 48211968.0,
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'POST',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.create_fork(
            '<SANDBOX_ID>',
            fork_id='<FORK_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/forks',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'forkId': '<FORK_ID>',
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_list_ports(self, m):
        data = {
            "total": 5.0,
            "ports": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.list_ports(
            '<SANDBOX_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/ports',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_create_port(self, m):
        data = {
            "port": 3000.0,
            "listening": True,
            "exposed": True,
            "url": "https://4b1e9c07d2a35f86e0c1-3000.fra.appwrite.space",
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'POST',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.create_port(
            '<SANDBOX_ID>',
            1,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/ports',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'port': 1,
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_delete_port(self, m):
        data = ''
        headers = {'Content-Type': 'application/json'}
        m.request(
            'DELETE',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.delete_port(
            '<SANDBOX_ID>',
            1,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/ports/1',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(sent, {})
        self.assertEqual(response, data)

    @requests_mock.Mocker()
    def test_list_processes(self, m):
        data = {
            "total": 5.0,
            "processes": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.list_processes(
            '<SANDBOX_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/processes',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_create_process(self, m):
        data = {
            "$id": "1",
            "command": "npm run dev",
            "pty": True,
            "running": True,
            "cols": 80.0,
            "rows": 24.0,
            "startedAt": "2020-10-15T06:38:00.000+00:00",
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'POST',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.create_process(
            '<SANDBOX_ID>',
            command='<COMMAND>',
            pty=False,
            cols=1,
            rows=1,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/processes',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'command': '<COMMAND>',
                'pty': False,
                'cols': 1,
                'rows': 1,
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_get_process(self, m):
        data = {
            "$id": "1",
            "command": "npm run dev",
            "pty": True,
            "running": True,
            "cols": 80.0,
            "rows": 24.0,
            "startedAt": "2020-10-15T06:38:00.000+00:00",
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.get_process(
            '<SANDBOX_ID>',
            '<PROCESS_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/processes/<PROCESS_ID>',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_delete_process(self, m):
        data = ''
        headers = {'Content-Type': 'application/json'}
        m.request(
            'DELETE',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.delete_process(
            '<SANDBOX_ID>',
            '<PROCESS_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/processes/<PROCESS_ID>',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(sent, {})
        self.assertEqual(response, data)

    @requests_mock.Mocker()
    def test_create_process_input(self, m):
        data = ''
        headers = {'Content-Type': 'application/json'}
        m.request(
            'POST',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.create_process_input(
            '<SANDBOX_ID>',
            '<PROCESS_ID>',
            '<DATA>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/processes/<PROCESS_ID>/input',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'data': '<DATA>',
            },
        )
        self.assertEqual(response, data)

    @requests_mock.Mocker()
    def test_get_process_output(self, m):
        data = {
            "data": "ready on port 3000\n",
            "offset": 0.0,
            "nextOffset": 19.0,
            "running": True,
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.get_process_output(
            '<SANDBOX_ID>',
            '<PROCESS_ID>',
            offset=1,
            wait=1,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/processes/<PROCESS_ID>/output',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'offset': ['1'],
                'wait': ['1'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_update_process_size(self, m):
        data = {
            "$id": "1",
            "command": "npm run dev",
            "pty": True,
            "running": True,
            "cols": 80.0,
            "rows": 24.0,
            "startedAt": "2020-10-15T06:38:00.000+00:00",
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'PATCH',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.update_process_size(
            '<SANDBOX_ID>',
            '<PROCESS_ID>',
            1,
            1,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/processes/<PROCESS_ID>/size',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'cols': 1,
                'rows': 1,
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_update_status(self, m):
        data = {
            "$id": "5e5ea5c16897e",
            "$createdAt": "2020-10-15T06:38:00.000+00:00",
            "$updatedAt": "2020-10-15T06:38:00.000+00:00",
            "image": "universal",
            "specification": "s-1vcpu-1gb",
            "status": "ready",
            "url": "https://s-9f3c1a04b7e28d65f1024c8ba3e7d95f.sandboxes.appwrite.network",
            "timeout": 300.0,
            "idleTimeout": 900.0,
            "storage": 48211968.0,
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'PATCH',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.sandboxes.update_status(
            '<SANDBOX_ID>',
            'stopped',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/sandboxes/<SANDBOX_ID>/status',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'status': 'stopped',
            },
        )
        self.assertEqual(response.to_dict(), data)
