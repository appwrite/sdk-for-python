from ..service import Service
from urllib.parse import quote
from typing import Any, Dict, List, Optional, Union, Type, TypeVar
from ..exception import AppwriteException
from appwrite.utils.deprecated import deprecated
from ..enums.browser import Browser
from ..enums.credit_card import CreditCard
from ..enums.flag import Flag
from ..input_file import InputFile
from ..models.account import Account
from ..enums.browser_theme import BrowserTheme
from ..enums.timezone import Timezone
from ..enums.browser_permission import BrowserPermission
from ..enums.image_format import ImageFormat
from ..input_file import InputFile
from ..models.team import Team

T = TypeVar('T')


class Avatars(Service):

    def __init__(self, client) -> None:
        super(Avatars, self).__init__(client)

    def get_browser(
        self,
        code: Browser,
        width: Optional[float] = None,
        height: Optional[float] = None,
        quality: Optional[float] = None,
    ) -> bytes:
        """
        You can use this endpoint to show different browser icons to your users. The code argument receives the browser code as it appears in your user [GET /account/sessions](https://appwrite.io/docs/references/cloud/client-web/account#getSessions) endpoint. Use width, height and quality arguments to change the output settings.

        When one dimension is specified and the other is 0, the image is scaled with preserved aspect ratio. If both dimensions are 0, the API provides an image at source quality. If dimensions are not specified, the default size of image returned is 100x100px.

        Parameters
        ----------
        code : Browser
            Browser Code.
        width : Optional[float]
            Image width. Pass an integer between 0 to 2000. Defaults to 100.
        height : Optional[float]
            Image height. Pass an integer between 0 to 2000. Defaults to 100.
        quality : Optional[float]
            Image quality. Pass an integer between 0 to 100. Defaults to keep existing image quality.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/browsers/{code}'
        api_params = {}
        if code is None:
            raise AppwriteException('Missing required parameter: "code"')
        api_path = api_path.replace('{code}', self._encode_path(code))
        if width is not None:
            api_params['width'] = self._normalize_value(width)
        if height is not None:
            api_params['height'] = self._normalize_value(height)
        if quality is not None:
            api_params['quality'] = self._normalize_value(quality)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'image/png',
            },
            api_params,
        )

        return response

    def get_credit_card(
        self,
        code: CreditCard,
        width: Optional[float] = None,
        height: Optional[float] = None,
        quality: Optional[float] = None,
    ) -> bytes:
        """
        The credit card endpoint will return you the icon of the credit card provider you need. Use width, height and quality arguments to change the output settings.

        When one dimension is specified and the other is 0, the image is scaled with preserved aspect ratio. If both dimensions are 0, the API provides an image at source quality. If dimensions are not specified, the default size of image returned is 100x100px.

        Parameters
        ----------
        code : CreditCard
            Credit Card Code. Possible values: amex, argencard, cabal, cencosud, diners, discover, elo, hipercard, jcb, mastercard, naranja, targeta-shopping, unionpay, visa, mir, maestro, rupay.
        width : Optional[float]
            Image width. Pass an integer between 0 to 2000. Defaults to 100.
        height : Optional[float]
            Image height. Pass an integer between 0 to 2000. Defaults to 100.
        quality : Optional[float]
            Image quality. Pass an integer between 0 to 100. Defaults to keep existing image quality.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/credit-cards/{code}'
        api_params = {}
        if code is None:
            raise AppwriteException('Missing required parameter: "code"')
        api_path = api_path.replace('{code}', self._encode_path(code))
        if width is not None:
            api_params['width'] = self._normalize_value(width)
        if height is not None:
            api_params['height'] = self._normalize_value(height)
        if quality is not None:
            api_params['quality'] = self._normalize_value(quality)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'image/png',
            },
            api_params,
        )

        return response

    def get_favicon(
        self,
        url: str,
    ) -> bytes:
        """
        Use this endpoint to fetch the favorite icon (AKA favicon) of any remote website URL.

        This endpoint does not follow HTTP redirects.

        Parameters
        ----------
        url : str
            Website URL which you want to fetch the favicon from.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/favicon'
        api_params = {}
        if url is None:
            raise AppwriteException('Missing required parameter: "url"')
        api_params['url'] = self._normalize_value(url)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'image/*',
            },
            api_params,
        )

        return response

    def get_flag(
        self,
        code: Flag,
        width: Optional[float] = None,
        height: Optional[float] = None,
        quality: Optional[float] = None,
    ) -> bytes:
        """
        You can use this endpoint to show different country flags icons to your users. The code argument receives the 2 letter country code. Use width, height and quality arguments to change the output settings. Country codes follow the [ISO 3166-1](https://en.wikipedia.org/wiki/ISO_3166-1) standard.

        When one dimension is specified and the other is 0, the image is scaled with preserved aspect ratio. If both dimensions are 0, the API provides an image at source quality. If dimensions are not specified, the default size of image returned is 100x100px.

        Parameters
        ----------
        code : Flag
            Country Code. ISO Alpha-2 country code format.
        width : Optional[float]
            Image width. Pass an integer between 0 to 2000. Defaults to 100.
        height : Optional[float]
            Image height. Pass an integer between 0 to 2000. Defaults to 100.
        quality : Optional[float]
            Image quality. Pass an integer between 0 to 100. Defaults to keep existing image quality.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/flags/{code}'
        api_params = {}
        if code is None:
            raise AppwriteException('Missing required parameter: "code"')
        api_path = api_path.replace('{code}', self._encode_path(code))
        if width is not None:
            api_params['width'] = self._normalize_value(width)
        if height is not None:
            api_params['height'] = self._normalize_value(height)
        if quality is not None:
            api_params['quality'] = self._normalize_value(quality)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'image/png',
            },
            api_params,
        )

        return response

    def get_image(
        self,
        url: str,
        width: Optional[float] = None,
        height: Optional[float] = None,
    ) -> bytes:
        """
        Use this endpoint to fetch a remote image URL and crop it to any image size you want. This endpoint is very useful if you need to crop and display remote images in your app or in case you want to make sure a 3rd party image is properly served using a TLS protocol.

        When one dimension is specified and the other is 0, the image is scaled with preserved aspect ratio. If both dimensions are 0, the API provides an image at source quality. If dimensions are not specified, the default size of image returned is 400x400px.

        This endpoint does not follow HTTP redirects.

        Parameters
        ----------
        url : str
            Image URL which you want to crop.
        width : Optional[float]
            Resize preview image width, Pass an integer between 0 to 2000. Defaults to 400.
        height : Optional[float]
            Resize preview image height, Pass an integer between 0 to 2000. Defaults to 400.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/image'
        api_params = {}
        if url is None:
            raise AppwriteException('Missing required parameter: "url"')
        api_params['url'] = self._normalize_value(url)
        if width is not None:
            api_params['width'] = self._normalize_value(width)
        if height is not None:
            api_params['height'] = self._normalize_value(height)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'image/*',
            },
            api_params,
        )

        return response

    def get_initials(
        self,
        name: Optional[str] = None,
        width: Optional[float] = None,
        height: Optional[float] = None,
        background: Optional[str] = None,
    ) -> bytes:
        """
        Use this endpoint to show your user initials avatar icon on your website or app. By default, this route will try to print your logged-in user name or email initials. You can also overwrite the user name if you pass the 'name' parameter. If no name is given and no user is logged, an empty avatar will be returned.

        You can use the color and background params to change the avatar colors. By default, a random theme will be selected. The random theme will persist for the user's initials when reloading the same theme will always return for the same initials.

        When one dimension is specified and the other is 0, the image is scaled with preserved aspect ratio. If both dimensions are 0, the API provides an image at source quality. If dimensions are not specified, the default size of image returned is 100x100px.

        Parameters
        ----------
        name : Optional[str]
            Full Name. When empty, current user name or email will be used. Max length: 128 chars.
        width : Optional[float]
            Image width. Pass an integer between 0 to 2000. Defaults to 100.
        height : Optional[float]
            Image height. Pass an integer between 0 to 2000. Defaults to 100.
        background : Optional[str]
            Changes background color. By default a random color will be picked and stay will persistent to the given name.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/initials'
        api_params = {}
        if name is not None:
            api_params['name'] = self._normalize_value(name)
        if width is not None:
            api_params['width'] = self._normalize_value(width)
        if height is not None:
            api_params['height'] = self._normalize_value(height)
        if background is not None:
            api_params['background'] = self._normalize_value(background)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'image/png',
            },
            api_params,
        )

        return response

    def get_photo(
        self,
        width: Optional[float] = None,
        height: Optional[float] = None,
        quality: Optional[float] = None,
        output: Optional[str] = None,
        rating: Optional[str] = None,
        user_id: Optional[str] = None,
        email_hash: Optional[str] = None,
        name: Optional[str] = None,
    ) -> bytes:
        """
        Returns the best available profile photo for a user. The endpoint tries each source in priority order and returns the first successful result: a custom uploaded photo (see avatars.updatePhoto), OAuth2 identity photo, Gravatar, Libravatar, Appwrite Initials, built-in static fallback.

        Passing `userId` — `current()` for the authenticated user — resolves the photo from everything known about that user: identity photos, email, and name. An explicit `emailHash` or `name` then overrides just that value, and the user's remaining sources stay in the chain. Without `userId`, passing `emailHash` and/or `name` resolves the avatar from those values alone: the hash is looked up on Gravatar and Libravatar, the name is rendered as initials, and the session user stays out of the chain so their own photo never shadows the avatar being asked for. When nothing is passed, the photo resolves for the currently authenticated user. Emails are only ever accepted pre-hashed, so no address ends up in a URL.

        Parameters
        ----------
        width : Optional[float]
            Output image width in pixels. Pass an integer between 0 and 2000. Defaults to 256.
        height : Optional[float]
            Output image height in pixels. Pass an integer between 0 and 2000. Defaults to 256.
        quality : Optional[float]
            Output image quality between 0 and 100. Defaults to 100.
        output : Optional[str]
            Output image format. Defaults to 'png'.
        rating : Optional[str]
            Maximum image rating to fetch from Gravatar/Libravatar. Defaults to 'g'.
        user_id : Optional[str]
            User ID to resolve the photo for. Pass 'current()' for the currently authenticated user. When omitted, the session user is used only if no emailHash and no name is passed.
        email_hash : Optional[str]
            SHA256 hash of the lowercase, trimmed email address to look up on Gravatar and Libravatar instead of the user's own email. Pass the hash, never the address itself.
        name : Optional[str]
            Name to render initials from instead of the user's own name. Max length: 128 chars.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/photo'
        api_params = {}
        if width is not None:
            api_params['width'] = self._normalize_value(width)
        if height is not None:
            api_params['height'] = self._normalize_value(height)
        if quality is not None:
            api_params['quality'] = self._normalize_value(quality)
        if output is not None:
            api_params['output'] = self._normalize_value(output)
        if rating is not None:
            api_params['rating'] = self._normalize_value(rating)
        if user_id is not None:
            api_params['userId'] = self._normalize_value(user_id)
        if email_hash is not None:
            api_params['emailHash'] = self._normalize_value(email_hash)
        if name is not None:
            api_params['name'] = self._normalize_value(name)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'image/*',
            },
            api_params,
        )

        return response

    def update_photo(
        self,
        file: InputFile,
        user_id: Optional[str] = None,
        on_progress=None,
        model_type: Type[T] = dict,
    ) -> Account[T]:
        """
        Update the profile photo of the currently authenticated user, or of the user passed as `userId`. Setting another user's photo needs the `users.write` scope, so only API keys and Console admins can pass `userId`. The uploaded image takes priority over every other photo source, including OAuth2 identity photos, Gravatar, and Libravatar. Updating an already customized photo replaces it. The image must be at most 5MB and is sent in a single request.

        Parameters
        ----------
        file : InputFile
            Binary image file of at most 5MB. Allowed file types are png, jpg, jpeg, and webp.
        user_id : Optional[str]
            User ID whose photo to change. Needs the `users.write` scope. Defaults to the currently authenticated user.
        on_progress : callable, optional
            Optional callback for upload progress

        model_type : Type[T], optional
            Pydantic model class for the user-defined data. Defaults to dict for backward compatibility.

        Returns
        -------
        Account[T]
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/photo'
        api_params = {}
        if file is None:
            raise AppwriteException('Missing required parameter: "file"')
        api_params['file'] = self._normalize_value(file)
        if user_id is not None:
            api_params['userId'] = self._normalize_value(user_id)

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
            method='put',
        )

        return Account.with_data(response, model_type)

    def delete_photo(
        self,
        user_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Delete the profile photo of the currently authenticated user, or of the user passed as `userId`, and store the built-in static placeholder in its place. The placeholder is the user's photo from then on, so it takes priority over every other photo source — OAuth2 identity photos, Gravatar, Libravatar, and initials — until a new photo is uploaded with avatars.updatePhoto.

        Parameters
        ----------
        user_id : Optional[str]
            User ID whose photo to change. Needs the `users.write` scope. Defaults to the currently authenticated user.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/photo'
        api_params = {}
        if user_id is not None:
            api_params['userId'] = self._normalize_value(user_id)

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

    def get_qr(
        self,
        text: str,
        size: Optional[float] = None,
        margin: Optional[float] = None,
        download: Optional[bool] = None,
    ) -> bytes:
        """
        Converts a given plain text to a QR code image. You can use the query parameters to change the size and style of the resulting image.

        Parameters
        ----------
        text : str
            Plain text to be converted to QR code image.
        size : Optional[float]
            QR code size. Pass an integer between 1 to 1000. Defaults to 400.
        margin : Optional[float]
            Margin from edge. Pass an integer between 0 to 10. Defaults to 1.
        download : Optional[bool]
            Return resulting image with 'Content-Disposition: attachment ' headers for the browser to start downloading it. Pass 0 for no header, or 1 for otherwise. Default value is set to 0.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/qr'
        api_params = {}
        if text is None:
            raise AppwriteException('Missing required parameter: "text"')
        api_params['text'] = self._normalize_value(text)
        if size is not None:
            api_params['size'] = self._normalize_value(size)
        if margin is not None:
            api_params['margin'] = self._normalize_value(margin)
        if download is not None:
            api_params['download'] = self._normalize_value(download)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'image/png',
            },
            api_params,
        )

        return response

    def get_screenshot(
        self,
        url: str,
        headers: Optional[Dict[str, Any]] = None,
        viewport_width: Optional[float] = None,
        viewport_height: Optional[float] = None,
        scale: Optional[float] = None,
        theme: Optional[BrowserTheme] = None,
        user_agent: Optional[str] = None,
        fullpage: Optional[bool] = None,
        locale: Optional[str] = None,
        timezone: Optional[Timezone] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        accuracy: Optional[float] = None,
        touch: Optional[bool] = None,
        permissions: Optional[List[BrowserPermission]] = None,
        sleep: Optional[float] = None,
        width: Optional[float] = None,
        height: Optional[float] = None,
        quality: Optional[float] = None,
        output: Optional[ImageFormat] = None,
    ) -> bytes:
        """
        Use this endpoint to capture a screenshot of any website URL. This endpoint uses a headless browser to render the webpage and capture it as an image.

        You can configure the browser viewport size, theme, user agent, geolocation, permissions, and more. Capture either just the viewport or the full page scroll.

        When width and height are specified, the image is resized accordingly. If both dimensions are 0, the API provides an image at original size. If dimensions are not specified, the default viewport size is 1280x720px.

        Set `output` to `auto` to receive avif or webp when the `Accept` header of your request supports it, falling back to png.

        Parameters
        ----------
        url : str
            Website URL which you want to capture.
        headers : Optional[Dict[str, Any]]
            HTTP headers to send with the browser request. Only Accept and Accept-Language are allowed. Defaults to empty.
        viewport_width : Optional[float]
            Browser viewport width. Pass an integer between 1 to 1920. Defaults to 1280.
        viewport_height : Optional[float]
            Browser viewport height. Pass an integer between 1 to 1080. Defaults to 720.
        scale : Optional[float]
            Browser scale factor. Pass a number between 0.1 to 3. Defaults to 1.
        theme : Optional[BrowserTheme]
            Browser theme. Pass "light" or "dark". Defaults to "light".
        user_agent : Optional[str]
            Custom user agent string. Defaults to browser default.
        fullpage : Optional[bool]
            Capture full page scroll. Pass 0 for viewport only, or 1 for full page. Defaults to 0.
        locale : Optional[str]
            Browser locale (e.g., "en-US", "fr-FR"). Defaults to browser default.
        timezone : Optional[Timezone]
            IANA timezone identifier (e.g., "America/New_York", "Europe/London"). Defaults to browser default.
        latitude : Optional[float]
            Geolocation latitude. Pass a number between -90 to 90. Defaults to 0.
        longitude : Optional[float]
            Geolocation longitude. Pass a number between -180 to 180. Defaults to 0.
        accuracy : Optional[float]
            Geolocation accuracy in meters. Pass a number between 0 to 100000. Defaults to 0.
        touch : Optional[bool]
            Enable touch support. Pass 0 for no touch, or 1 for touch enabled. Defaults to 0.
        permissions : Optional[List[BrowserPermission]]
            Browser permissions to grant. Pass an array of permission names like ["geolocation", "camera", "microphone"]. Defaults to empty.
        sleep : Optional[float]
            Wait time in seconds before taking the screenshot. Pass an integer between 0 to 10. Defaults to 0.
        width : Optional[float]
            Output image width. Pass 0 to use original width, or an integer between 1 to 2000. Defaults to 0 (original width).
        height : Optional[float]
            Output image height. Pass 0 to use original height, or an integer between 1 to 2000. Defaults to 0 (original height).
        quality : Optional[float]
            Screenshot quality. Pass an integer between 0 to 100. Defaults to keep existing image quality.
        output : Optional[ImageFormat]
            Output format type (jpeg, jpg, png, gif, webp, heic and avif). Pass auto to serve avif or webp when the Accept header of your request supports it, falling back to png.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/screenshots'
        api_params = {}
        if url is None:
            raise AppwriteException('Missing required parameter: "url"')
        api_params['url'] = self._normalize_value(url)
        if headers is not None:
            api_params['headers'] = self._normalize_value(headers)
        if viewport_width is not None:
            api_params['viewportWidth'] = self._normalize_value(viewport_width)
        if viewport_height is not None:
            api_params['viewportHeight'] = self._normalize_value(viewport_height)
        if scale is not None:
            api_params['scale'] = self._normalize_value(scale)
        if theme is not None:
            api_params['theme'] = self._normalize_value(theme)
        if user_agent is not None:
            api_params['userAgent'] = self._normalize_value(user_agent)
        if fullpage is not None:
            api_params['fullpage'] = self._normalize_value(fullpage)
        if locale is not None:
            api_params['locale'] = self._normalize_value(locale)
        if timezone is not None:
            api_params['timezone'] = self._normalize_value(timezone)
        if latitude is not None:
            api_params['latitude'] = self._normalize_value(latitude)
        if longitude is not None:
            api_params['longitude'] = self._normalize_value(longitude)
        if accuracy is not None:
            api_params['accuracy'] = self._normalize_value(accuracy)
        if touch is not None:
            api_params['touch'] = self._normalize_value(touch)
        if permissions is not None:
            api_params['permissions'] = self._normalize_value(permissions)
        if sleep is not None:
            api_params['sleep'] = self._normalize_value(sleep)
        if width is not None:
            api_params['width'] = self._normalize_value(width)
        if height is not None:
            api_params['height'] = self._normalize_value(height)
        if quality is not None:
            api_params['quality'] = self._normalize_value(quality)
        if output is not None:
            api_params['output'] = self._normalize_value(output)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'image/*',
            },
            api_params,
        )

        return response

    def get_team_photo(
        self,
        team_id: str,
        width: Optional[float] = None,
        height: Optional[float] = None,
        quality: Optional[float] = None,
        output: Optional[str] = None,
    ) -> bytes:
        """
        Returns the photo of a team: the uploaded photo (see avatars.updateTeamPhoto), else the initials of the team name, else a built-in static placeholder.

        Parameters
        ----------
        team_id : str
            Team ID.
        width : Optional[float]
            Output image width in pixels. Pass an integer between 0 and 2000. Defaults to 256.
        height : Optional[float]
            Output image height in pixels. Pass an integer between 0 and 2000. Defaults to 256.
        quality : Optional[float]
            Output image quality between 0 and 100. Defaults to 100.
        output : Optional[str]
            Output image format. Defaults to 'png'.
        Returns
        -------
        bytes
            Response as bytes

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/teams/{teamId}/photo'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        if width is not None:
            api_params['width'] = self._normalize_value(width)
        if height is not None:
            api_params['height'] = self._normalize_value(height)
        if quality is not None:
            api_params['quality'] = self._normalize_value(quality)
        if output is not None:
            api_params['output'] = self._normalize_value(output)

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'image/*',
            },
            api_params,
        )

        return response

    def update_team_photo(
        self,
        team_id: str,
        file: InputFile,
        on_progress=None,
        model_type: Type[T] = dict,
    ) -> Team[T]:
        """
        Update the photo of a team. Updating an already customized photo replaces it. The image must be at most 5MB and is sent in a single request.

        Parameters
        ----------
        team_id : str
            Team ID.
        file : InputFile
            Binary image file of at most 5MB. Allowed file types are png, jpg, jpeg, and webp.
        on_progress : callable, optional
            Optional callback for upload progress

        model_type : Type[T], optional
            Pydantic model class for the user-defined data. Defaults to dict for backward compatibility.

        Returns
        -------
        Team[T]
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/teams/{teamId}/photo'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if file is None:
            raise AppwriteException('Missing required parameter: "file"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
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
            method='put',
        )

        return Team.with_data(response, model_type)

    def delete_team_photo(
        self,
        team_id: str,
    ) -> Dict[str, Any]:
        """
        Delete the photo of a team and store the built-in static placeholder in its place. The placeholder is the team's photo from then on, so it takes priority over the initials of the team name until a new photo is uploaded with avatars.updateTeamPhoto.

        Parameters
        ----------
        team_id : str
            Team ID.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/avatars/teams/{teamId}/photo'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))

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
