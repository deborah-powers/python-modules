#!/usr/bin/python3.10
# -*- coding: utf-8 -*-
from googleApi import setService

scopesInvalid =[ 'https://photospicker.googleapis.com', 'https://photospicker.googleapis.com/v1/sessions', 'https://www.googleapis.com/auth/photospicker.mediaitems.readonly', 'https://www.googleapis.com/auth/photoslibrary.readonly' ]
scopes =[ 'https://www.googleapis.com/auth/photoslibrary.readonly' ]

service = setService ('photos', 'photospicker', scopes, 'v1')

#print (service.__dir__())
#print (service.sessions())

"""
tuto: https://developers.google.com/photos/overview/configure-your-app?hl=fr
projet: https://console.cloud.google.com/apis/library?hl=fr&project=photos-deborah
"""