import os
import logging
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request

logger = logging.getLogger(__name__)

def create_service(client_secret_file, api_name, api_version, *scopes, prefix=''):
    """
    Create a Google API service instance.

    Args:
    client_secret_file: Path to the client secret JSON file
    api_name: Name of the API service
    api_version: Version of the API
    scopes: Authorization scopes required for the API
    prefix: Optional prefix for token filename
    Returns:
    Google API service instance or None if creation failed
    """

    CLIENT_SECRET_FILE = client_secret_file
    API_SERVICE_NAME = api_name
    API_VERSION = api_version
    SCOPES = [scope for scope in scopes[0]]
    creds = None
    
    # Resolve working directory based on the client secret file location
    working_dir = os.path.dirname(os.path.abspath(CLIENT_SECRET_FILE))
    token_dir = 'token files'

    token_file = f'token_{API_SERVICE_NAME}_{API_VERSION}_{prefix}.json'
    token_dir_path = os.path.join(working_dir, token_dir)
    token_file_path = os.path.join(token_dir_path, token_file)
    
    if not os.path.exists(token_dir_path):
        os.mkdir(token_dir_path)

    if os.path.exists(token_file_path):
        creds = Credentials.from_authorized_user_file(token_file_path, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            logger.info("Refreshing expired credentials.")
            creds.refresh(Request())
        else:
            logger.info("Starting local server to fetch new credentials.")
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
            
            with open(token_file_path, 'w') as token:
                token.write(creds.to_json())

    try:
        service = build(API_SERVICE_NAME, API_VERSION, credentials=creds, static_discovery=False)
        return service
    except Exception as e:
        logger.error(f"An error occurred while creating service: {e}")
        if os.path.exists(token_file_path):
            os.remove(token_file_path)
            logger.info(f"Removed corrupted token file: {token_file_path}")
        return None