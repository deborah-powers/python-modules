#!/usr/bin/python3.10
# -*- coding: utf-8 -*-
from googleApi import setService

scopesInvalid =[ 'https://photospicker.googleapis.com', 'https://photospicker.googleapis.com/v1/sessions', 'https://www.googleapis.com/auth/photospicker.mediaitems.readonly', 'https://www.googleapis.com/auth/photoslibrary' ]
scopes =[ 'https://www.googleapis.com/auth/photospicker.mediaitems.readonly', 'https://www.googleapis.com/auth/photoslibrary.readonly.appcreateddata' ]

service = setService ('photos', 'photospicker', scopes, 'v1')
mediaItems = service.mediaItems()
mediaList = mediaItems.list (pageSize=25)
mediaExec = mediaList.execute()
nextPageToken = mediaExec.get ('nextPageToken')


"""
File "C:\\Users\\deborah.powers\\Desktop\\python\\photos.py", line 9, in <module>
    print (service.mediaItems().list().execute())
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\\Users\\deborah.powers\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\googleapiclient\\_helpers.py", line 130, in positional_wrapper
    return wrapped(*args, **kwargs)
  File "C:\\Users\\deborah.powers\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\googleapiclient\\http.py", line 938, in execute
    raise HttpError(resp, content, uri=self.uri)
googleapiclient.errors.HttpError: <HttpError 400 when requesting https://photospicker.googleapis.com/v1/mediaItems?alt=json returned "Invalid request found. See error details for a description of each violation.". Details: "[{'@type': 'type.googleapis.com/google.rpc.ErrorInfo', 'reason': 'REQUEST_INVALID', 'domain': 'photos.googleapis.com'}, {'@type': 'type.googleapis.com/google.rpc.BadRequest', 'fieldViolations': [{'field': 'session_id', 'description': 'The given session UUID is not a valid UUID.'}]}]">

==

google.auth.exceptions.RefreshError: (‘invalid_grant: Bad Request’, {‘error’: ‘invalid_grant’, ‘error_description’: ‘Bad Request’})
This error catch's all errors related to invalid/expired/revoked tokens and doesn't really gives any more details.
Recently I have encountered the error myself while trying to extract data from Google Sheets while using the ‘gspread’ library in Python.
The error was raising every time I was trying to preformed authentication on an old python project that I wanted to complete.
Of to google I went and found an great article that explains many fixes to the issue, but my problem was much simpler than them.
The problem simply was that my ‘authorized_user.json’ was outdated.
The solution (Windows): Go to the ./AppData/Roaming/gspread folder (usually located under the ‘./Users/user-name’ folder) and DELETE it.
Then run your code again and the login page will appear again and the file will be generated again automatically.
Good Luck.

print (service.__dir__())
print (service.sessions().__dir__())
print (mediaList.__dir__())
service._dynamic_attrs = [ 'new_batch_http_request', 'mediaItems', 'sessions' ]

projet: https://console.cloud.google.com/apis/library?hl=fr&project=photos-deborah
https://stackoverflow.com/questions/50573196/access-google-photo-api-with-python-using-google-api-python-client
https://developers.google.com/photos/library/reference/rest/v1/mediaItems?hl=fr
https://developers.google.com/photos/overview/configure-your-app?hl=fr
https://developers.google.com/photos/overview/about?hl=fr
https://learndataanalysis.org/mediaitems-resource-google-photos-api-and-python-part-3/
"""