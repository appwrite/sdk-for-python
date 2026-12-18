from ..service import Service
from urllib.parse import quote
from typing import Any, Dict, List, Optional, Union
from ..exception import AppwriteException
from appwrite.utils.deprecated import deprecated
from ..models.sandbox_list import SandboxList
from ..models.sandbox import Sandbox
from ..models.sandbox_execution import SandboxExecution
from ..models.sandbox_file_list import SandboxFileList
from ..input_file import InputFile
from ..models.sandbox_file import SandboxFile
from ..models.sandbox_port_list import SandboxPortList
from ..models.sandbox_port import SandboxPort
from ..models.sandbox_process_list import SandboxProcessList
from ..models.sandbox_process import SandboxProcess
from ..models.sandbox_process_output import SandboxProcessOutput


class Sandboxes(Service):

    def __init__(self, client) -> None:
        super(Sandboxes, self).__init__(client)

    def list(
        self,
        queries: Optional[List[str]] = None,
        total: Optional[bool] = None,
    ) -> SandboxList:
        """
        List the sandboxes of the project. URLs are left out of the list; get a sandbox to read its URL.

        Parameters
        ----------
        queries : Optional[List[str]]
            Array of query strings generated using the Query class provided by the SDK. [Learn more about queries](https://appwrite.io/docs/queries). Maximum of 100 queries are allowed, each 4096 characters long. You may filter on the following attributes: image, specification, status
        total : Optional[bool]
            When set to false, the total count returned will be 0 and will not be calculated.
        Returns
        -------
        SandboxList
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes'
        api_params = {}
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

        return self._parse_response(response, model=SandboxList)

    def create(
        self,
        sandbox_id: str,
        specification: Optional[str] = None,
        timeout: Optional[float] = None,
        idle_timeout: Optional[float] = None,
        variables: Optional[Dict[str, Any]] = None,
    ) -> Sandbox:
        """
        Create an isolated sandbox and wait until it is ready. Every sandbox runs the same prepared image, with Node.js, Bun, Deno, Python, Go and Rust installed through mise, and the Appwrite CLI, git, gh and common build tools. Then run commands in it with create execution, manage its files, and start background processes and terminals. Variables are set in the environment of everything the sandbox runs. A sandbox is stopped after `idleTimeout` seconds without traffic: its files, including packages installed anywhere in it, are saved and the sandbox starts again on the next call that uses it. Running processes do not survive a stop.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID. Choose a custom ID or generate a random ID with `ID.unique()`. Valid chars are a-z, A-Z, 0-9, period, hyphen, and underscore. Can't start with a special char. Max length is 36 chars.
        specification : Optional[str]
            CPU and memory size of the sandbox. Your plan sets which sizes are available, as it does for functions.
        timeout : Optional[float]
            Maximum duration of one request to the sandbox URL, in seconds. 0 means no limit. Defaults to 300.
        idle_timeout : Optional[float]
            Seconds without traffic after which the sandbox is stopped. Your plan sets the maximum. Defaults to 900.
        variables : Optional[Dict[str, Any]]
            Environment variables every command, process and terminal in the sandbox inherits, as an object of names to string values. Names use letters, digits and underscores, cannot start with a digit or `SANDBOX_`, and at most 100 are allowed. Variables are stored encrypted, to set again when the sandbox starts after a stop, and never returned.
        Returns
        -------
        Sandbox
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes'
        api_params = {}
        if sandbox_id is None:
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        api_params['sandboxId'] = self._normalize_value(sandbox_id)
        if specification is not None:
            api_params['specification'] = self._normalize_value(specification)
        if timeout is not None:
            api_params['timeout'] = self._normalize_value(timeout)
        if idle_timeout is not None:
            api_params['idleTimeout'] = self._normalize_value(idle_timeout)
        if variables is not None:
            api_params['variables'] = self._normalize_value(variables)

        response = self.client.call(
            'post',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=Sandbox)

    def get(
        self,
        sandbox_id: str,
    ) -> Sandbox:
        """
        Get a sandbox by its unique ID, including its current status and URL. A sandbox removed by its idle timeout is no longer found.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        Returns
        -------
        Sandbox
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=Sandbox)

    def delete(
        self,
        sandbox_id: str,
    ) -> Dict[str, Any]:
        """
        Delete a sandbox, running or stopped. Its URL and the URLs of its exposed ports stop working immediately, and its files are discarded: a stopped sandbox's saved files can no longer be started from.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))

        response = self.client.call(
            'delete',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return response

    def create_execution(
        self,
        sandbox_id: str,
        command: str,
        timeout: Optional[float] = None,
    ) -> SandboxExecution:
        """
        Run a shell command in a sandbox and wait for it to exit. The command runs through `/bin/sh -c` in the workspace directory, with the sandbox's variables. One execution runs at a time per sandbox; for commands that should run alongside each other, keep running, or stream their output as it is written, start a process instead.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        command : str
            Shell command to run.
        timeout : Optional[float]
            Seconds after which the command and everything it started are killed, with exit code 124. Defaults to 60, at most 300.
        Returns
        -------
        SandboxExecution
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/executions'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if command is None:
            raise AppwriteException('Missing required parameter: "command"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_params['command'] = self._normalize_value(command)
        if timeout is not None:
            api_params['timeout'] = self._normalize_value(timeout)

        response = self.client.call(
            'post',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SandboxExecution)

    def list_files(
        self,
        sandbox_id: str,
        path: Optional[str] = None,
    ) -> SandboxFileList:
        """
        List the files and directories in a directory of a sandbox's workspace.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        path : Optional[str]
            Directory path, relative to the workspace. Defaults to the workspace itself.
        Returns
        -------
        SandboxFileList
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/files'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        if path is not None:
            api_params['path'] = self._normalize_value(path)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SandboxFileList)

    def create_file(
        self,
        sandbox_id: str,
        path: str,
        file: InputFile,
        on_progress=None,
    ) -> SandboxFile:
        """
        Upload a file into a sandbox's workspace, creating its parent directories and replacing a file already at the path. Files are limited to 5 MB; for larger files, download them from inside the sandbox with an execution.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        path : str
            File path, relative to the workspace.
        file : InputFile
            Binary file, at most 5 MB. Appwrite SDKs provide helpers to handle file input. [Learn about file input](https://appwrite.io/docs/products/storage/upload-download#input-file).
        on_progress : callable, optional
            Optional callback for upload progress

        Returns
        -------
        SandboxFile
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/files'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if path is None:
            raise AppwriteException('Missing required parameter: "path"')
        if file is None:
            raise AppwriteException('Missing required parameter: "file"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_params['path'] = self._normalize_value(path)
        api_params['file'] = self._normalize_value(file)

        param_name = 'file'

        upload_id = ''

        response = self.client.chunked_upload(
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'multipart/form-data',
                'accept': 'application/json',
            },
            api_params,
            param_name,
            on_progress,
            upload_id,
            method='post',
        )

        return self._parse_response(response, model=SandboxFile)

    def delete_file(
        self,
        sandbox_id: str,
        path: str,
    ) -> Dict[str, Any]:
        """
        Delete a file from a sandbox's workspace. A directory is deleted with everything in it.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        path : str
            File or directory path, relative to the workspace. The workspace itself cannot be deleted.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/files'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if path is None:
            raise AppwriteException('Missing required parameter: "path"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_params['path'] = self._normalize_value(path)

        response = self.client.call(
            'delete',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return response

    def get_file_download(
        self,
        sandbox_id: str,
        path: str,
    ) -> bytes:
        """
        Download a file from a sandbox's workspace. Files are limited to 50 MB; for larger files, upload them from inside the sandbox with an execution.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        path : str
            File path, relative to the workspace.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/files/download'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if path is None:
            raise AppwriteException('Missing required parameter: "path"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_params['path'] = self._normalize_value(path)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': '*/*',
            },
            api_params,
        )

        return response

    def create_fork(
        self,
        sandbox_id: str,
        fork_id: Optional[str] = None,
    ) -> Sandbox:
        """
        Create a new sandbox from the files of an existing one, and wait until it is ready. The fork starts with every file the source sandbox has at the moment of the call, including packages installed anywhere in it, and runs with the same size, timeouts and variables. From then on the two are independent: changes in one never reach the other. A running source keeps running: its files are saved first, which pauses new requests to it for a moment. A stopped source is forked from the files it saved when it stopped. Running processes are not copied, and the fork gets its own URL and preview URLs.

        Parameters
        ----------
        sandbox_id : str
            ID of the sandbox to fork.
        fork_id : Optional[str]
            ID of the new sandbox. Choose a custom ID or generate a random ID with `ID.unique()`. Valid chars are a-z, A-Z, 0-9, period, hyphen, and underscore. Can't start with a special char. Max length is 36 chars.
        Returns
        -------
        Sandbox
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/forks'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        if fork_id is not None:
            api_params['forkId'] = self._normalize_value(fork_id)

        response = self.client.call(
            'post',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=Sandbox)

    def list_ports(
        self,
        sandbox_id: str,
    ) -> SandboxPortList:
        """
        List a sandbox's ports: those something listens on, such as a dev server, and those exposed to the internet, each exposed one with its public URL. Nothing has to be declared: a server shows up as soon as it listens. A port is reachable from the internet only once it is exposed. Like an execution, this answers 409 while another execution runs.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        Returns
        -------
        SandboxPortList
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/ports'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SandboxPortList)

    def create_port(
        self,
        sandbox_id: str,
        port: float,
    ) -> SandboxPort:
        """
        Expose a port of a sandbox to the internet, such as a dev server's. The port gets its own public URL, which anyone can open, and which reaches only this port. A sandbox's ports are closed until exposed. Nothing has to listen on the port yet, and the URL stays the same while the sandbox is stopped and started again. Delete the port to close it.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        port : float
            TCP port to expose.
        Returns
        -------
        SandboxPort
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/ports'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if port is None:
            raise AppwriteException('Missing required parameter: "port"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_params['port'] = self._normalize_value(port)

        response = self.client.call(
            'post',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SandboxPort)

    def delete_port(
        self,
        sandbox_id: str,
        port: float,
    ) -> Dict[str, Any]:
        """
        Close an exposed port of a sandbox. Its URL stops working within seconds and is never handed out again: exposing the port again gives it a new URL. Whatever listens on the port keeps running inside the sandbox.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        port : float
            Exposed TCP port.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/ports/{port}'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if port is None:
            raise AppwriteException('Missing required parameter: "port"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_path = api_path.replace('{port}', self._encode_path(port))

        response = self.client.call(
            'delete',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return response

    def list_processes(
        self,
        sandbox_id: str,
    ) -> SandboxProcessList:
        """
        List the processes of a sandbox, running and exited. A sandbox keeps up to 32: the oldest exited ones are dropped to make room for new ones.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        Returns
        -------
        SandboxProcessList
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/processes'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SandboxProcessList)

    def create_process(
        self,
        sandbox_id: str,
        command: Optional[str] = None,
        pty: Optional[bool] = None,
        cols: Optional[float] = None,
        rows: Optional[float] = None,
    ) -> SandboxProcess:
        """
        Start a process in a sandbox that runs in the background, alongside executions and other processes: a dev server, a watcher, a long build. Read what it writes with get process output, send it input, and delete it to stop it.

        Set `pty` to run it on a terminal of `cols` by `rows`. Without a `command`, a terminal runs an interactive shell: type into it with create process input, draw its screen from get process output, and resize it with update process size.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        command : Optional[str]
            Shell command to run. Required unless `pty` is set, where it defaults to an interactive shell.
        pty : Optional[bool]
            Run the process on a terminal. Defaults to false.
        cols : Optional[float]
            Terminal width in columns. Defaults to 80.
        rows : Optional[float]
            Terminal height in rows. Defaults to 24.
        Returns
        -------
        SandboxProcess
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/processes'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        if command is not None:
            api_params['command'] = self._normalize_value(command)
        if pty is not None:
            api_params['pty'] = self._normalize_value(pty)
        if cols is not None:
            api_params['cols'] = self._normalize_value(cols)
        if rows is not None:
            api_params['rows'] = self._normalize_value(rows)

        response = self.client.call(
            'post',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SandboxProcess)

    def get_process(
        self,
        sandbox_id: str,
        process_id: str,
    ) -> SandboxProcess:
        """
        Get a process of a sandbox, including whether it is still running and its exit code once it has exited.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        process_id : str
            Process ID.
        Returns
        -------
        SandboxProcess
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/processes/{processId}'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if process_id is None or process_id == '':
            raise AppwriteException('Missing required parameter: "process_id"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_path = api_path.replace('{processId}', self._encode_path(process_id))

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SandboxProcess)

    def delete_process(
        self,
        sandbox_id: str,
        process_id: str,
    ) -> Dict[str, Any]:
        """
        Delete a process from a sandbox. A running process is killed first, together with everything it started. Its output can no longer be read afterwards.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        process_id : str
            Process ID.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/processes/{processId}'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if process_id is None or process_id == '':
            raise AppwriteException('Missing required parameter: "process_id"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_path = api_path.replace('{processId}', self._encode_path(process_id))

        response = self.client.call(
            'delete',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return response

    def create_process_input(
        self,
        sandbox_id: str,
        process_id: str,
        data: str,
    ) -> Dict[str, Any]:
        """
        Send input to a running process: written to its stdin, or typed into its terminal, where control characters such as `\\u0003` for Ctrl+C reach it as keystrokes. Include the newline to submit a line.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        process_id : str
            Process ID.
        data : str
            Input to send.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/processes/{processId}/input'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if process_id is None or process_id == '':
            raise AppwriteException('Missing required parameter: "process_id"')
        if data is None:
            raise AppwriteException('Missing required parameter: "data"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_path = api_path.replace('{processId}', self._encode_path(process_id))
        api_params['data'] = self._normalize_value(data)

        response = self.client.call(
            'post',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return response

    def get_process_output(
        self,
        sandbox_id: str,
        process_id: str,
        offset: Optional[float] = None,
        wait: Optional[float] = None,
    ) -> SandboxProcessOutput:
        """
        Read what a process has written since `offset`, stdout and stderr together in the order written. With `wait`, the request waits up to that many seconds for output when there is none yet, so calling it in a loop from `nextOffset` streams the output as it is written. Once `running` is false and `data` is empty, everything has been read.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        process_id : str
            Process ID.
        offset : Optional[float]
            Byte offset to read from: 0, or the `nextOffset` of the previous read. Defaults to 0.
        wait : Optional[float]
            Seconds to wait for output when there is none at `offset` yet. Defaults to 0, at most 30.
        Returns
        -------
        SandboxProcessOutput
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/processes/{processId}/output'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if process_id is None or process_id == '':
            raise AppwriteException('Missing required parameter: "process_id"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_path = api_path.replace('{processId}', self._encode_path(process_id))
        if offset is not None:
            api_params['offset'] = self._normalize_value(offset)
        if wait is not None:
            api_params['wait'] = self._normalize_value(wait)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SandboxProcessOutput)

    def update_process_size(
        self,
        sandbox_id: str,
        process_id: str,
        cols: float,
        rows: float,
    ) -> SandboxProcess:
        """
        Resize the terminal of a running process, for example when the window showing it is resized. Programs running on it are told of the new size.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        process_id : str
            Process ID.
        cols : float
            Terminal width in columns.
        rows : float
            Terminal height in rows.
        Returns
        -------
        SandboxProcess
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/processes/{processId}/size'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if process_id is None or process_id == '':
            raise AppwriteException('Missing required parameter: "process_id"')
        if cols is None:
            raise AppwriteException('Missing required parameter: "cols"')
        if rows is None:
            raise AppwriteException('Missing required parameter: "rows"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_path = api_path.replace('{processId}', self._encode_path(process_id))
        api_params['cols'] = self._normalize_value(cols)
        api_params['rows'] = self._normalize_value(rows)

        response = self.client.call(
            'patch',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SandboxProcess)

    def update_status(
        self,
        sandbox_id: str,
        status: str,
    ) -> Sandbox:
        """
        Stop or start a sandbox. Stopping saves every file in the sandbox, including packages installed anywhere in it, then frees its compute. A stop answers at once with the sandbox `stopping`, and it becomes `stopped` when its files are saved; it cannot be started again until then. If the save fails, the sandbox keeps running and returns to `ready`. A stopped sandbox does not count toward your plan's running sandboxes. Starting brings it back with its files, variables and preview URLs, at a new sandbox URL. Running processes do not survive a stop. A stopped sandbox also starts by itself on the next call that runs a command, starts a process or works on its files. Calls on an existing process, and listing processes or ports, never start it: a stopped sandbox has no processes and no listening ports.

        Parameters
        ----------
        sandbox_id : str
            Sandbox ID.
        status : str
            Status to move the sandbox to: `stopped` to stop it, `ready` to start it.
        Returns
        -------
        Sandbox
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/sandboxes/{sandboxId}/status'
        api_params = {}
        if sandbox_id is None or sandbox_id == '':
            raise AppwriteException('Missing required parameter: "sandbox_id"')
        if status is None:
            raise AppwriteException('Missing required parameter: "status"')
        api_path = api_path.replace('{sandboxId}', self._encode_path(sandbox_id))
        api_params['status'] = self._normalize_value(status)

        response = self.client.call(
            'patch',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=Sandbox)
