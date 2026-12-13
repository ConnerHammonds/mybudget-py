from dotenv import load_dotenv 
import os

from plaid import Plaid, PlaidEnvironment

def create_client():
    load_dotenv()

    #plaid env variables loaded in
    client = Plaid(
        environment=os.getenv("PLAID_BASE_URL"),
        client_id = os.getenv("PLAID_CLIENT_ID"),
        secret = os.getenv("PLAID_SECRET")
    )
    return client


