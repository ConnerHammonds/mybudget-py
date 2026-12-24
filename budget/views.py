from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from models import User

#Plaid Imports
from plaid import create_token, exchange_public_token
from services import create_client

#This request will be made by the application after the user logs into the app
#It could also happen when they click "Connect Bank"
@require_POST
def create_link_token(request):
    #Call the DB using the Django ORM to get the user's id to attach to the response
    client = create_client()
    client_user_id = 123 #sample ID for now
 
    # Create a link_token for the given user
    response = client.link.create_token(
            products=["transactions"],
            client_name="MyBudget",
            country_codes=['US'],
            redirect_uri='https://domainname.com/oauth-page.html',
            language='en',
            webhook='https://webhook.example.com',
            user={'client_user_id': client_user_id}
        )

    # Send the data to the client
    return JsonResponse(response.dict())

@require_POST
def exchange_token(request):
    client = create_client()

    public_token = request.public_token
    response = client.item.exchange_public_token(public_token=public_token)

    # These values should be saved to a persistent database and
    # associated with the currently signed-in user
    access_token = response.access_token
    item_id = response.item_id

    #save to db under the authenticated user
    user = request.user
    user.access_token = access_token
    user.item_id = item_id
    user.save()

    #if response is bad, return Failure, else
    return JsonResponse({"public_token_exchange": "Success"})





# PLAID WORKFLOW
#
# Create link token (create_link_token)
# Create Link instance using token from previous step
# Get an access token by exchanging public token calling exchange endpoint
# Call /transactions/sync
#   First time it's called, there is no cursor value
#   All subsequent calls need a next_cursor value which will be returned in the call
