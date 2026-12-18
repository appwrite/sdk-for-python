from ..service import Service
from urllib.parse import quote
from typing import Any, Dict, List, Optional, Union, Type, TypeVar
from ..exception import AppwriteException
from appwrite.utils.deprecated import deprecated
from ..models.team_list import TeamList
from ..models.team import Team
from ..models.app_installation_list import AppInstallationList
from ..models.app_installation import AppInstallation
from ..models.membership_list import MembershipList
from ..models.membership import Membership
from ..models.preferences import Preferences
from ..models.sso_domain_list import SsoDomainList
from ..models.sso_domain import SsoDomain
from ..models.sso_provider_list import SsoProviderList
from ..models.sso_provider import SsoProvider

T = TypeVar('T')


class Teams(Service):

    def __init__(self, client) -> None:
        super(Teams, self).__init__(client)

    def list(
        self,
        queries: Optional[List[str]] = None,
        search: Optional[str] = None,
        total: Optional[bool] = None,
        model_type: Type[T] = dict,
    ) -> TeamList[T]:
        """
        Get a list of all the teams in which the current user is a member. You can use the parameters to filter your results.

        Parameters
        ----------
        queries : Optional[List[str]]
            Array of query strings generated using the Query class provided by the SDK. [Learn more about queries](https://appwrite.io/docs/queries). Maximum of 100 queries are allowed, each 4096 characters long. You may filter on the following attributes: name, total, billingPlan
        search : Optional[str]
            Search term to filter your list results. Max length: 256 chars.
        total : Optional[bool]
            When set to false, the total count returned will be 0 and will not be calculated.
        model_type : Type[T], optional
            Pydantic model class for the user-defined data. Defaults to dict for backward compatibility.

        Returns
        -------
        TeamList[T]
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams'
        api_params = {}
        if queries is not None:
            api_params['queries'] = self._normalize_value(queries)
        if search is not None:
            api_params['search'] = self._normalize_value(search)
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

        return TeamList.with_data(response, model_type)

    def create(
        self,
        team_id: str,
        name: str,
        roles: Optional[List[str]] = None,
        model_type: Type[T] = dict,
    ) -> Team[T]:
        """
        Create a new team. The user who creates the team will automatically be assigned as the owner of the team. Only the users with the owner role can invite new members, add new owners and delete or update the team.

        Parameters
        ----------
        team_id : str
            Team ID. Choose a custom ID or generate a random ID with `ID.unique()`. Valid chars are a-z, A-Z, 0-9, period, hyphen, and underscore. Can't start with a special char. Max length is 36 chars.
        name : str
            Team name. Max length: 128 chars.
        roles : Optional[List[str]]
            Array of strings. Use this param to set the roles in the team for the user who created it. The default role is **owner**. A role can be any string. Learn more about [roles and permissions](https://appwrite.io/docs/permissions). Maximum of 100 roles are allowed, each 81 characters long.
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

        api_path = '/teams'
        api_params = {}
        if team_id is None:
            raise AppwriteException('Missing required parameter: "team_id"')
        if name is None:
            raise AppwriteException('Missing required parameter: "name"')
        api_params['teamId'] = self._normalize_value(team_id)
        api_params['name'] = self._normalize_value(name)
        if roles is not None:
            api_params['roles'] = self._normalize_value(roles)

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

        return Team.with_data(response, model_type)

    def get(
        self,
        team_id: str,
        model_type: Type[T] = dict,
    ) -> Team[T]:
        """
        Get a team by its ID. All team members have read access for this resource.

        Parameters
        ----------
        team_id : str
            Team ID.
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

        api_path = '/teams/{teamId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return Team.with_data(response, model_type)

    def update_name(
        self,
        team_id: str,
        name: str,
        model_type: Type[T] = dict,
    ) -> Team[T]:
        """
        Update the team's name by its unique ID.

        Parameters
        ----------
        team_id : str
            Team ID.
        name : str
            New team name. Max length: 128 chars.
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

        api_path = '/teams/{teamId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if name is None:
            raise AppwriteException('Missing required parameter: "name"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_params['name'] = self._normalize_value(name)

        response = self.client.call(
            'put',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return Team.with_data(response, model_type)

    def delete(
        self,
        team_id: str,
    ) -> Dict[str, Any]:
        """
        Delete a team using its ID. Only team members with the owner role can delete the team.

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

        api_path = '/teams/{teamId}'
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

    def list_installations(
        self,
        team_id: str,
        queries: Optional[List[str]] = None,
        total: Optional[bool] = None,
    ) -> AppInstallationList:
        """
        List app installations on a team. Any team member can read installations.

        Parameters
        ----------
        team_id : str
            Team ID.
        queries : Optional[List[str]]
            Array of query strings generated using the Query class provided by the SDK. [Learn more about queries](https://appwrite.io/docs/queries). Maximum of 100 queries are allowed, each 4096 characters long.
        total : Optional[bool]
            When set to false, the total count returned will be 0 and will not be calculated.
        Returns
        -------
        AppInstallationList
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/installations'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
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

        return self._parse_response(response, model=AppInstallationList)

    def create_installation(
        self,
        team_id: str,
        app_id: str,
        authorization_details: Optional[str] = None,
    ) -> AppInstallation:
        """
        Install an app on a team. When authenticated as a user, only team members with the owner role can install apps. Requests using an API key or in admin mode can install apps on any team. The installation is granted the scopes the app currently requests.

        Parameters
        ----------
        team_id : str
            Team ID.
        app_id : str
            Application unique ID.
        authorization_details : Optional[str]
            Authorization details granted to the installation as a JSON array of objects, each with a `type` and app-defined fields. The Appwrite Console stores authorized project IDs here.
        Returns
        -------
        AppInstallation
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/installations'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if app_id is None:
            raise AppwriteException('Missing required parameter: "app_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_params['appId'] = self._normalize_value(app_id)
        if authorization_details is not None:
            api_params['authorizationDetails'] = self._normalize_value(authorization_details)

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

        return self._parse_response(response, model=AppInstallation)

    def get_installation(
        self,
        team_id: str,
        installation_id: str,
    ) -> AppInstallation:
        """
        Get an app installation on a team by its unique ID. Any team member can read installations.

        Parameters
        ----------
        team_id : str
            Team ID.
        installation_id : str
            Installation unique ID.
        Returns
        -------
        AppInstallation
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/installations/{installationId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if installation_id is None or installation_id == '':
            raise AppwriteException('Missing required parameter: "installation_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{installationId}', self._encode_path(installation_id))

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=AppInstallation)

    def update_installation(
        self,
        team_id: str,
        installation_id: str,
        authorization_details: Optional[str] = None,
    ) -> AppInstallation:
        """
        Update an app installation on a team. Only team members with the owner role can update installations. The installation's granted scopes are refreshed to the scopes the app currently requests; previously issued installation access tokens are revoked.

        Parameters
        ----------
        team_id : str
            Team ID.
        installation_id : str
            Installation unique ID.
        authorization_details : Optional[str]
            Authorization details granted to the installation as a JSON array of objects, each with a `type` and app-defined fields. Omit to keep the current value.
        Returns
        -------
        AppInstallation
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/installations/{installationId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if installation_id is None or installation_id == '':
            raise AppwriteException('Missing required parameter: "installation_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{installationId}', self._encode_path(installation_id))
        if authorization_details is not None:
            api_params['authorizationDetails'] = self._normalize_value(authorization_details)

        response = self.client.call(
            'put',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=AppInstallation)

    def delete_installation(
        self,
        team_id: str,
        installation_id: str,
    ) -> Dict[str, Any]:
        """
        Uninstall an app from a team by its installation ID. Only team members with the owner role can remove installations. Previously issued installation access tokens are revoked.

        Parameters
        ----------
        team_id : str
            Team ID.
        installation_id : str
            Installation unique ID.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/installations/{installationId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if installation_id is None or installation_id == '':
            raise AppwriteException('Missing required parameter: "installation_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{installationId}', self._encode_path(installation_id))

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

    def list_memberships(
        self,
        team_id: str,
        queries: Optional[List[str]] = None,
        search: Optional[str] = None,
        total: Optional[bool] = None,
    ) -> MembershipList:
        """
        Use this endpoint to list a team's members using the team's ID. All team members have read access to this endpoint. Hide sensitive attributes from the response by toggling membership privacy in the Console.

        Parameters
        ----------
        team_id : str
            Team ID.
        queries : Optional[List[str]]
            Array of query strings generated using the Query class provided by the SDK. [Learn more about queries](https://appwrite.io/docs/queries). Maximum of 100 queries are allowed, each 4096 characters long. You may filter on the following attributes: userId, teamId, invited, joined, confirm, roles
        search : Optional[str]
            Search term to filter your list results. Max length: 256 chars.
        total : Optional[bool]
            When set to false, the total count returned will be 0 and will not be calculated.
        Returns
        -------
        MembershipList
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/memberships'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        if queries is not None:
            api_params['queries'] = self._normalize_value(queries)
        if search is not None:
            api_params['search'] = self._normalize_value(search)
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

        return self._parse_response(response, model=MembershipList)

    def create_membership(
        self,
        team_id: str,
        roles: List[str],
        email: Optional[str] = None,
        user_id: Optional[str] = None,
        phone: Optional[str] = None,
        url: Optional[str] = None,
        name: Optional[str] = None,
        membership_id: Optional[str] = None,
    ) -> Membership:
        """
        Invite a new member to join your team. Provide an ID for existing users, or invite unregistered users using an email or phone number. If initiated from a Client SDK, Appwrite will send an email or sms with a link to join the team to the invited user, and an account will be created for them if one doesn't exist. If initiated from a Server SDK, the new member will be added automatically to the team.

        You only need to provide one of a user ID, email, or phone number. Appwrite will prioritize accepting the user ID > email > phone number if you provide more than one of these parameters.

        Use the `url` parameter to redirect the user from the invitation email to your app. After the user is redirected, use the [Update Team Membership Status](https://appwrite.io/docs/references/cloud/client-web/teams#updateMembershipStatus) endpoint to allow the user to accept the invitation to the team.

        Please note that to avoid a [Redirect Attack](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md) Appwrite will accept the only redirect URLs under the domains you have added as a platform on the Appwrite Console.

        Parameters
        ----------
        team_id : str
            Team ID.
        roles : List[str]
            Array of strings. Use this param to set the user roles in the team. A role can be any string. Learn more about [roles and permissions](https://appwrite.io/docs/permissions). Maximum of 100 roles are allowed, each 81 characters long.
        email : Optional[str]
            Email of the new team member.
        user_id : Optional[str]
            ID of the user to be added to a team.
        phone : Optional[str]
            Phone number. Format this number with a leading '+' and a country code, e.g., +16175551212.
        url : Optional[str]
            URL to redirect the user back to your app from the invitation email. This parameter is not required when an API key is supplied. Only URLs from hostnames in your project platform list are allowed. This requirement helps to prevent an [open redirect](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html) attack against your project API.
        name : Optional[str]
            Name of the new team member. Max length: 128 chars.
        membership_id : Optional[str]
            Membership ID. Choose a custom ID or generate a random ID with `ID.unique()`. Valid chars are a-z, A-Z, 0-9, period, hyphen, and underscore. Can't start with a special char. Max length is 36 chars.
        Returns
        -------
        Membership
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/memberships'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if roles is None:
            raise AppwriteException('Missing required parameter: "roles"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        if email is not None:
            api_params['email'] = self._normalize_value(email)
        if user_id is not None:
            api_params['userId'] = self._normalize_value(user_id)
        if phone is not None:
            api_params['phone'] = self._normalize_value(phone)
        api_params['roles'] = self._normalize_value(roles)
        if url is not None:
            api_params['url'] = self._normalize_value(url)
        if name is not None:
            api_params['name'] = self._normalize_value(name)
        if membership_id is not None:
            api_params['membershipId'] = self._normalize_value(membership_id)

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

        return self._parse_response(response, model=Membership)

    def get_membership(
        self,
        team_id: str,
        membership_id: str,
    ) -> Membership:
        """
        Get a team member by the membership unique id. All team members have read access for this resource. Hide sensitive attributes from the response by toggling membership privacy in the Console.

        Parameters
        ----------
        team_id : str
            Team ID.
        membership_id : str
            Membership ID.
        Returns
        -------
        Membership
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/memberships/{membershipId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if membership_id is None or membership_id == '':
            raise AppwriteException('Missing required parameter: "membership_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{membershipId}', self._encode_path(membership_id))

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=Membership)

    def update_membership(
        self,
        team_id: str,
        membership_id: str,
        roles: List[str],
    ) -> Membership:
        """
        Modify the roles of a team member. Only team members with the owner role have access to this endpoint. Learn more about [roles and permissions](https://appwrite.io/docs/permissions).

        Parameters
        ----------
        team_id : str
            Team ID.
        membership_id : str
            Membership ID.
        roles : List[str]
            An array of strings. Use this param to set the user's roles in the team. A role can be any string. Learn more about [roles and permissions](https://appwrite.io/docs/permissions). Maximum of 100 roles are allowed, each 81 characters long.
        Returns
        -------
        Membership
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/memberships/{membershipId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if membership_id is None or membership_id == '':
            raise AppwriteException('Missing required parameter: "membership_id"')
        if roles is None:
            raise AppwriteException('Missing required parameter: "roles"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{membershipId}', self._encode_path(membership_id))
        api_params['roles'] = self._normalize_value(roles)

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

        return self._parse_response(response, model=Membership)

    def delete_membership(
        self,
        team_id: str,
        membership_id: str,
    ) -> Dict[str, Any]:
        """
        This endpoint allows a user to leave a team or for a team owner to delete the membership of any other team member. You can also use this endpoint to delete a user membership even if it is not accepted.

        Parameters
        ----------
        team_id : str
            Team ID.
        membership_id : str
            Membership ID.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/memberships/{membershipId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if membership_id is None or membership_id == '':
            raise AppwriteException('Missing required parameter: "membership_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{membershipId}', self._encode_path(membership_id))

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

    def update_membership_status(
        self,
        team_id: str,
        membership_id: str,
        user_id: str,
        secret: str,
    ) -> Membership:
        """
        Use this endpoint to allow a user to accept an invitation to join a team after being redirected back to your app from the invitation email received by the user.

        If the request is successful, a session for the user is automatically created.

        Parameters
        ----------
        team_id : str
            Team ID.
        membership_id : str
            Membership ID.
        user_id : str
            User ID.
        secret : str
            Secret key.
        Returns
        -------
        Membership
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/memberships/{membershipId}/status'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if membership_id is None or membership_id == '':
            raise AppwriteException('Missing required parameter: "membership_id"')
        if user_id is None:
            raise AppwriteException('Missing required parameter: "user_id"')
        if secret is None:
            raise AppwriteException('Missing required parameter: "secret"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{membershipId}', self._encode_path(membership_id))
        api_params['userId'] = self._normalize_value(user_id)
        api_params['secret'] = self._normalize_value(secret)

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

        return self._parse_response(response, model=Membership)

    def get_prefs(
        self,
        team_id: str,
        model_type: Type[T] = dict,
    ) -> Preferences[T]:
        """
        Get the team's shared preferences by its unique ID. If a preference doesn't need to be shared by all team members, prefer storing them in [user preferences](https://appwrite.io/docs/references/cloud/client-web/account#getPrefs).

        Parameters
        ----------
        team_id : str
            Team ID.
        model_type : Type[T], optional
            Pydantic model class for the user-defined data. Defaults to dict for backward compatibility.

        Returns
        -------
        Preferences[T]
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/prefs'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return Preferences.with_data(response, model_type)

    def update_prefs(
        self,
        team_id: str,
        prefs: Dict[str, Any],
        model_type: Type[T] = dict,
    ) -> Preferences[T]:
        """
        Update the team's preferences by its unique ID. The object you pass is stored as is and replaces any previous value. The maximum allowed prefs size is 64kB and throws an error if exceeded.

        Parameters
        ----------
        team_id : str
            Team ID.
        prefs : Dict[str, Any]
            Prefs key-value JSON object.
        model_type : Type[T], optional
            Pydantic model class for the user-defined data. Defaults to dict for backward compatibility.

        Returns
        -------
        Preferences[T]
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/prefs'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if prefs is None:
            raise AppwriteException('Missing required parameter: "prefs"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_params['prefs'] = self._normalize_value(prefs)

        response = self.client.call(
            'put',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return Preferences.with_data(response, model_type)

    def list_sso_domains(
        self,
        team_id: str,
        queries: Optional[List[str]] = None,
        total: Optional[bool] = None,
    ) -> SsoDomainList:
        """
        List the domains a team claimed for single sign-on, with their verification status and the TXT record that proves each one.

        Parameters
        ----------
        team_id : str
            Team ID.
        queries : Optional[List[str]]
            Array of query strings generated using the Query class provided by the SDK. [Learn more about queries](https://appwrite.io/docs/queries). Maximum of 100 queries are allowed, each 4096 characters long. You may filter on the following attributes: domain, status
        total : Optional[bool]
            When set to false, the total count returned will be 0 and will not be calculated.
        Returns
        -------
        SsoDomainList
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/sso/domains'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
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

        return self._parse_response(response, model=SsoDomainList)

    def create_sso_domain(
        self,
        team_id: str,
        domain: str,
    ) -> SsoDomain:
        """
        Claim a domain for the team's single sign-on. Prove the team owns it by adding the TXT record the response names (`recordName` holding `recordValue`), then verify it with `updateSSODomainStatus`. The team's identity providers sign in only emails on its verified domains.

        Parameters
        ----------
        team_id : str
            Team ID.
        domain : str
            Domain, for example `example.com`.
        Returns
        -------
        SsoDomain
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/sso/domains'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if domain is None:
            raise AppwriteException('Missing required parameter: "domain"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_params['domain'] = self._normalize_value(domain)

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

        return self._parse_response(response, model=SsoDomain)

    def get_sso_domain(
        self,
        team_id: str,
        domain_id: str,
    ) -> SsoDomain:
        """
        Get one of a team's SSO domains, with its verification status and the TXT record that proves it.

        Parameters
        ----------
        team_id : str
            Team ID.
        domain_id : str
            Domain ID.
        Returns
        -------
        SsoDomain
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/sso/domains/{domainId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if domain_id is None or domain_id == '':
            raise AppwriteException('Missing required parameter: "domain_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{domainId}', self._encode_path(domain_id))

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SsoDomain)

    def delete_sso_domain(
        self,
        team_id: str,
        domain_id: str,
    ) -> Dict[str, Any]:
        """
        Release one of a team's SSO domains. The team's identity providers stop signing in emails on it; people who already joined stay members.

        Parameters
        ----------
        team_id : str
            Team ID.
        domain_id : str
            Domain ID.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/sso/domains/{domainId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if domain_id is None or domain_id == '':
            raise AppwriteException('Missing required parameter: "domain_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{domainId}', self._encode_path(domain_id))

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

    def update_sso_domain_status(
        self,
        team_id: str,
        domain_id: str,
    ) -> SsoDomain:
        """
        Verify a team's SSO domain: checks the TXT record the domain names (`recordName` holding `recordValue`), and marks the domain verified when it is there.

        Parameters
        ----------
        team_id : str
            Team ID.
        domain_id : str
            Domain ID.
        Returns
        -------
        SsoDomain
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/sso/domains/{domainId}/status'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if domain_id is None or domain_id == '':
            raise AppwriteException('Missing required parameter: "domain_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{domainId}', self._encode_path(domain_id))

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

        return self._parse_response(response, model=SsoDomain)

    def list_sso_providers(
        self,
        team_id: str,
        queries: Optional[List[str]] = None,
        total: Optional[bool] = None,
    ) -> SsoProviderList:
        """
        List the team's identity providers for single sign-on. Client secrets are never returned.

        Parameters
        ----------
        team_id : str
            Team ID.
        queries : Optional[List[str]]
            Array of query strings generated using the Query class provided by the SDK. [Learn more about queries](https://appwrite.io/docs/queries). Maximum of 100 queries are allowed, each 4096 characters long. You may filter on the following attributes: name, type, enabled
        total : Optional[bool]
            When set to false, the total count returned will be 0 and will not be calculated.
        Returns
        -------
        SsoProviderList
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/sso/providers'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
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

        return self._parse_response(response, model=SsoProviderList)

    def create_oidc_sso_provider(
        self,
        team_id: str,
        name: str,
        roles: List[str],
        client_id: str,
        client_secret: str,
        well_known_url: Optional[str] = None,
        authorization_url: Optional[str] = None,
        token_url: Optional[str] = None,
        user_info_url: Optional[str] = None,
        enabled: Optional[bool] = None,
    ) -> SsoProvider:
        """
        Connect an OpenID Connect identity provider to the team for single sign-on. People with an email on one of the team's verified SSO domains sign in through it and join the team with its roles. Pass the discovery URL; the authorization, token and user info URLs override what it publishes. Only team owners can connect identity providers.

        Parameters
        ----------
        team_id : str
            Team ID.
        name : str
            Name people see when they choose how to sign in, for example `Okta`.
        roles : List[str]
            Roles people get when they join the team through this identity provider, for example `["developer"]`. At least one is required.
        client_id : str
            Client ID of the application registered at the identity provider.
        client_secret : str
            Client secret of that application.
        well_known_url : Optional[str]
            OpenID Connect discovery URL, for example `https://example.okta.com/.well-known/openid-configuration`.
        authorization_url : Optional[str]
            Authorization endpoint. Required without a discovery URL.
        token_url : Optional[str]
            Token endpoint. Required without a discovery URL.
        user_info_url : Optional[str]
            User info endpoint. Required without a discovery URL.
        enabled : Optional[bool]
            Whether people can sign in through the identity provider.
        Returns
        -------
        SsoProvider
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/sso/providers/oidc'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if name is None:
            raise AppwriteException('Missing required parameter: "name"')
        if roles is None:
            raise AppwriteException('Missing required parameter: "roles"')
        if client_id is None:
            raise AppwriteException('Missing required parameter: "client_id"')
        if client_secret is None:
            raise AppwriteException('Missing required parameter: "client_secret"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_params['name'] = self._normalize_value(name)
        api_params['roles'] = self._normalize_value(roles)
        api_params['clientId'] = self._normalize_value(client_id)
        api_params['clientSecret'] = self._normalize_value(client_secret)
        if well_known_url is not None:
            api_params['wellKnownURL'] = self._normalize_value(well_known_url)
        if authorization_url is not None:
            api_params['authorizationURL'] = self._normalize_value(authorization_url)
        if token_url is not None:
            api_params['tokenURL'] = self._normalize_value(token_url)
        if user_info_url is not None:
            api_params['userInfoURL'] = self._normalize_value(user_info_url)
        if enabled is not None:
            api_params['enabled'] = self._normalize_value(enabled)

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

        return self._parse_response(response, model=SsoProvider)

    def update_oidc_sso_provider(
        self,
        team_id: str,
        provider_id: str,
        name: str,
        roles: List[str],
        client_id: str,
        client_secret: Optional[str] = None,
        well_known_url: Optional[str] = None,
        authorization_url: Optional[str] = None,
        token_url: Optional[str] = None,
        user_info_url: Optional[str] = None,
        enabled: Optional[bool] = None,
    ) -> SsoProvider:
        """
        Update one of the team's OpenID Connect identity providers. Omit the client secret to keep the stored one. Only team owners can change identity providers.

        Parameters
        ----------
        team_id : str
            Team ID.
        provider_id : str
            Identity provider ID.
        name : str
            Name people see when they choose how to sign in.
        roles : List[str]
            Roles people get when they join the team through this identity provider. At least one is required.
        client_id : str
            Client ID of the application registered at the identity provider.
        client_secret : Optional[str]
            Client secret of that application. Omit to keep the stored one.
        well_known_url : Optional[str]
            OpenID Connect discovery URL.
        authorization_url : Optional[str]
            Authorization endpoint. Required without a discovery URL.
        token_url : Optional[str]
            Token endpoint. Required without a discovery URL.
        user_info_url : Optional[str]
            User info endpoint. Required without a discovery URL.
        enabled : Optional[bool]
            Whether people can sign in through the identity provider.
        Returns
        -------
        SsoProvider
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/sso/providers/oidc/{providerId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if provider_id is None or provider_id == '':
            raise AppwriteException('Missing required parameter: "provider_id"')
        if name is None:
            raise AppwriteException('Missing required parameter: "name"')
        if roles is None:
            raise AppwriteException('Missing required parameter: "roles"')
        if client_id is None:
            raise AppwriteException('Missing required parameter: "client_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{providerId}', self._encode_path(provider_id))
        api_params['name'] = self._normalize_value(name)
        api_params['roles'] = self._normalize_value(roles)
        api_params['clientId'] = self._normalize_value(client_id)
        if client_secret is not None:
            api_params['clientSecret'] = self._normalize_value(client_secret)
        if well_known_url is not None:
            api_params['wellKnownURL'] = self._normalize_value(well_known_url)
        if authorization_url is not None:
            api_params['authorizationURL'] = self._normalize_value(authorization_url)
        if token_url is not None:
            api_params['tokenURL'] = self._normalize_value(token_url)
        if user_info_url is not None:
            api_params['userInfoURL'] = self._normalize_value(user_info_url)
        if enabled is not None:
            api_params['enabled'] = self._normalize_value(enabled)

        response = self.client.call(
            'put',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'content-type': 'application/json',
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SsoProvider)

    def get_sso_provider(
        self,
        team_id: str,
        provider_id: str,
    ) -> SsoProvider:
        """
        Get one of the team's identity providers for single sign-on. The client secret is never returned.

        Parameters
        ----------
        team_id : str
            Team ID.
        provider_id : str
            Identity provider ID.
        Returns
        -------
        SsoProvider
            API response as a typed Pydantic model

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/sso/providers/{providerId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if provider_id is None or provider_id == '':
            raise AppwriteException('Missing required parameter: "provider_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{providerId}', self._encode_path(provider_id))

        response = self.client.call(
            'get',
            api_path,
            {
                'X-Appwrite-Project': self.client.get_config('project'),
                'accept': 'application/json',
            },
            api_params,
        )

        return self._parse_response(response, model=SsoProvider)

    def delete_sso_provider(
        self,
        team_id: str,
        provider_id: str,
    ) -> Dict[str, Any]:
        """
        Disconnect one of the team's identity providers. People who joined through it stay members.

        Parameters
        ----------
        team_id : str
            Team ID.
        provider_id : str
            Identity provider ID.
        Returns
        -------
        Dict[str, Any]
            API response as a dictionary

        Raises
        ------
        AppwriteException
            If API request fails
        """

        api_path = '/teams/{teamId}/sso/providers/{providerId}'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if provider_id is None or provider_id == '':
            raise AppwriteException('Missing required parameter: "provider_id"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_path = api_path.replace('{providerId}', self._encode_path(provider_id))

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

    def update_sso_required(
        self,
        team_id: str,
        required: bool,
        model_type: Type[T] = dict,
    ) -> Team[T]:
        """
        Require single sign-on for a team, or stop requiring it. While required, members with an email on the team's verified domains can reach the team only on a session from single sign-on. Owners are never required: they can always sign in with any method, so a broken identity provider cannot lock the team out. Requiring it needs a verified domain and an enabled identity provider.

        Parameters
        ----------
        team_id : str
            Team ID.
        required : bool
            Whether members on the team's verified domains must reach it through single sign-on. Owners are exempt and can always sign in with any method.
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

        api_path = '/teams/{teamId}/sso/required'
        api_params = {}
        if team_id is None or team_id == '':
            raise AppwriteException('Missing required parameter: "team_id"')
        if required is None:
            raise AppwriteException('Missing required parameter: "required"')
        api_path = api_path.replace('{teamId}', self._encode_path(team_id))
        api_params['required'] = self._normalize_value(required)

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

        return Team.with_data(response, model_type)
