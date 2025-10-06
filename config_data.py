import os
from dotenv import load_dotenv
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,  # Set the logging level
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",  # Define the log format
    datefmt="%Y-%m-%d %H:%M:%S",  # Define the date format,
    filename="log_file.log",
    filemode = "w+"
    
)

load_dotenv()

azure_headers = {
    'Content-Type': 'application/json',
    "Authorization": os.getenv("azure_token")
    }

azure_headers_add_suite = {
    'Authorization': os.getenv("azure_token"),
    'Accept': 'application/json;api-version=7.1-preview.1',
    'Content-Type': 'application/json',
    'X-TFS-Session': '813f1c33-4c88-4916-82a2-367872d5c46c',
    'X-VSS-ClientAuthProvider': 'MsalTokenProvider',
    'X-TFS-FedAuthRedirect': 'Suppress'
}

azure_headers_add_test_case = {
    'Content-Type': 'application/json-patch+json',
    'Accept': 'application/json',
    'Authorization': os.getenv("azure_token"),
}
uvp_header = {
    'Content-Type': 'application/json', 
    "Authorization":  os.getenv("uvp_token")
    }


openai_api_key = os.getenv("open_ai_key")
plan_id = 20048
UVP_Releases_2025_suite_id = 20049
user_story_endpoint = f"https://dev.azure.com/ICCUNV/UVP/_apis/testplan/Plans/{plan_id}/Suites/%s/TestCase?" 
test_case_endpoint = "https://dev.azure.com/ICCUNV/_apis/wit/workItems/%s"
add_test_case_to_test_suite_endpoint = "https://dev.azure.com/ICCUNV/UVP/_apis/test/Plans/20048/suites/%s/testcases/%s?api-version=7.1-preview.3"
add_test_case_endpoint = "https://dev.azure.com/ICCUNV/UVP/_apis/wit/workitems/$Test%20Case?api-version=7.1-preview.3"
suite_endpoint = f"https://dev.azure.com/ICCUNV/UVP/_apis/testplan/Plans/{plan_id}/Suites"
uvp_ticket_endpoint = "https://api.clickup.com/api/v2/task/%s"
uvp_comment_endpoint = "https://api.clickup.com/api/v2/task/%s/comment"
get_custom_fields_api = "https://api.clickup.com/api/v2/list/144535033/field"