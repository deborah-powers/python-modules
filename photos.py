#!/usr/bin/python3.10
# -*- coding: utf-8 -*-
from googleApi import setService

scopesInvalid =[ 'https://photospicker.googleapis.com', 'https://photospicker.googleapis.com/v1/sessions', 'https://www.googleapis.com/auth/photospicker.mediaitems.readonly', 'https://www.googleapis.com/auth/photoslibrary' ]
scopes =[ 'https://www.googleapis.com/auth/photospicker.mediaitems.readonly', 'https://www.googleapis.com/auth/photoslibrary.readonly.appcreateddata' ]

service = setService ('photos', 'photospicker', scopes, 'v1')

#print (service.__dir__())
#print (service.sessions())

"""
projet: https://console.cloud.google.com/apis/library?hl=fr&project=photos-deborah
https://stackoverflow.com/questions/50573196/access-google-photo-api-with-python-using-google-api-python-client
https://developers.google.com/photos/library/reference/rest/v1/mediaItems?hl=fr
https://developers.google.com/photos/overview/configure-your-app?hl=fr
https://developers.google.com/photos/overview/about?hl=fr
"""