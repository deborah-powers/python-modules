#!/usr/bin/python3.10
# -*- coding: utf-8 -*-
from googleApi import setService

scopesInvalid =[ 'https://photospicker.googleapis.com', 'https://photospicker.googleapis.com/v1/sessions', 'https://www.googleapis.com/auth/photospicker.mediaitems.readonly', 'https://www.googleapis.com/auth/photoslibrary' ]
scopes =[ 'https://www.googleapis.com/auth/photospicker.mediaitems.readonly', 'https://www.googleapis.com/auth/photoslibrary.readonly.appcreateddata' ]

service = setService ('photos', 'photospicker', scopes, 'v1')
mediaItems = service.mediaItems()
mediaList = mediaItems.list()
print (mediaList, mediaList.__dir__())
mediaExec = mediaList.execute()

"""
File "C:\\Users\\deborah.powers\\Desktop\\python\\photos.py", line 9, in <module>
    print (service.mediaItems().list().execute())
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\\Users\\deborah.powers\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\googleapiclient\\_helpers.py", line 130, in positional_wrapper
    return wrapped(*args, **kwargs)
  File "C:\\Users\\deborah.powers\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\googleapiclient\\http.py", line 938, in execute
    raise HttpError(resp, content, uri=self.uri)
googleapiclient.errors.HttpError: <HttpError 400 when requesting https://photospicker.googleapis.com/v1/mediaItems?alt=json returned "Invalid request found. See error details for a description of each violation.". Details: "[{'@type': 'type.googleapis.com/google.rpc.ErrorInfo', 'reason': 'REQUEST_INVALID', 'domain': 'photos.googleapis.com'}, {'@type': 'type.googleapis.com/google.rpc.BadRequest', 'fieldViolations': [{'field': 'session_id', 'description': 'The given session UUID () is not a valid UUID.'}]}]">

print (service.__dir__())
service._dynamic_attrs = [ 'new_batch_http_request', 'mediaItems', 'sessions' ]

projet: https://console.cloud.google.com/apis/library?hl=fr&project=photos-deborah
https://stackoverflow.com/questions/50573196/access-google-photo-api-with-python-using-google-api-python-client
https://developers.google.com/photos/library/reference/rest/v1/mediaItems?hl=fr
https://developers.google.com/photos/overview/configure-your-app?hl=fr
https://developers.google.com/photos/overview/about?hl=fr
"""