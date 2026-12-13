from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly

#Plaid Imports
from plaid import create_token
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



