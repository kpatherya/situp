# import modules
import http.client, urllib
import os

# create connection
conn = http.client.HTTPSConnection("api.pushover.net:443")


conn.request("POST", "/1/messages.json",
  urllib.parse.urlencode({
    "token": os.environ["PUSHOVER_TOKEN"],
    "user": os.environ["PUSHOVER_USER"],
    "title": "Kausar Patherya",
    "message": "I think this is finally working",
    "url": "",
    "priority": "1",  # set high priority to trigger vibration
  }), { "Content-type": "application/x-www-form-urlencoded" })

# get response
conn.getresponse()