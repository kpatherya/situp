# import modules
import http.client, urllib

# create connection
conn = http.client.HTTPSConnection("api.pushover.net:443")

""" for Kausar's primary phone """
# User key: REMOVED_PUSHOVER_KEY
# Token: REMOVED_PUSHOVER_KEY
""" for Kausar's secondary phone """
# User key: REMOVED_PUSHOVER_KEY
# Token key: REMOVED_PUSHOVER_KEY
''' Justins phone '''
# User key: REMOVED_PUSHOVER_KEY
# Token key: REMOVED_PUSHOVER_KEY

conn.request("POST", "/1/messages.json",
  urllib.parse.urlencode({
    "token": "REMOVED_PUSHOVER_KEY",
    "user": "REMOVED_PUSHOVER_KEY",
    "title": "Kausar Patherya",
    "message": "I think this is finally working",
    "url": "",
    "priority": "1",  # set high priority to trigger vibration
  }), { "Content-type": "application/x-www-form-urlencoded" })

# get response
conn.getresponse()