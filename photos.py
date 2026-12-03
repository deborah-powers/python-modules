#!/usr/bin/python3.10
# -*- coding: utf-8 -*-
import webbrowser
from googleApi import setService

scopesInvalid =[ 'https://photospicker.googleapis.com', 'https://photospicker.googleapis.com/v1/sessions', 'https://www.googleapis.com/auth/photospicker.mediaitems.readonly', 'https://www.googleapis.com/auth/photoslibrary' ]
scopes =[
	'https://www.googleapis.com/auth/photoslibrary.appendonly',
	'https://www.googleapis.com/auth/photoslibrary.edit.appcreateddata',
	'https://www.googleapis.com/auth/photoslibrary.readonly',
	'https://www.googleapis.com/auth/photoslibrary.readonly.appcreateddata',
	'https://www.googleapis.com/auth/photoslibrary.sharing'
]

service = setService ('photos', 'photoslibrary', scopes, 'v1')
mediaItems = service.mediaItems()
mediaList = mediaItems.list (pageSize=2).execute()
print (mediaList)

"""
albums = service.albums()
albumList = albums.list (pageSize=1).execute()	# pageSize peut aller de 1 à 10

nextPageToken = albumList['nextPageToken']
print ('0', nextPageToken)

counter =0
while nextPageToken and counter <20:
	albumList = albums.list (pageSize=1, pageToken=nextPageToken).execute()	# pageSize peut aller de 1 à 10
	counter +=1
	print (counter, albumList, albumList['mediaItems'])
	nextPageToken = albumList['nextPageToken']

print (service.__dir__())
print (service.sessions().__dir__())
print (mediaList.__dir__())
print ('albums\n', albums, '\n', albums._dynamic_attrs)
service._dynamic_attrs = [ 'new_batch_http_request', 'mediaItems', 'sessions' ]

day, month, year = ('0', '6', '2025')	# Day or month may be 0 => full month resp. year
nextPageToken = mediaList['nextPageToken']

results = mediaItems.search (body={ "filters": {"dateFilter": {"dates": [{"day": day, "month": month, "year": year}]}}, "pageSize": 10, "pageToken": nextPageToken }).execute()
print ('results', results)

"""
def testerPhotopickerRate():
	service = setService ('photos', 'photospicker', scopes, 'v1')
	sessionList = service.sessions()
	sessionActive = sessionList.create().execute()
	webbrowser.register ('chrome', None, webbrowser.BackgroundBrowser ('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'))
	controller = webbrowser.get (using='chrome')
	fileToRead = controller.open (sessionActive['pickerUri'] + '/autoclose')
	print (sessionActive)

"""
  File "C:\\Users\\deborah.powers\\Desktop\\python\\photos.py", line 21, in <module>
    "pageSize": 10, "pageToken": nextPageToken }).execute()
  File "C:\\Users\\deborah.powers\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\googleapiclient\\http.py", line 938, in execute
    raise HttpError(resp, content, uri=self.uri)
googleapiclient.errors.HttpError: <HttpError 400 when requesting https://photoslibrary.googleapis.com/v1/mediaItems:search?alt=json returned "Invalid resume token.". Details: "Invalid resume token.">

== api google photoslibrary

pour les media et les albums, list et search renvoient un dictionnaire ne contenant que nextPageToken
mediaList = mediaItems.list (pageSize=2).execute()
problème de scope. https://www.googleapis.com/auth/photoslibrary.readonly.appcreateddata applique son nom, seul les éléments créés exclusivement avec google photo sont récupérables

== api google photospicker

mediaSearch = mediaItems.search().execute()

** si j'ai affaire à une requette http

rajouter execute à sa suite. maRequete.execute()

** The given session UUID is not a valid UUID

il manque la session et son id.
sessionList = service.sessions()
sessionActive = sessionList.create().execute()

==

projet: https://console.cloud.google.com/apis/library?hl=fr&project=photos-deborah
https://developers.google.com/photos/picker/guides/media-items?hl=fr
https://developers.google.com/photos/picker/guides/get-started-picker?hl=fr
https://developers.google.com/photos/library/reference/rest?hl=fr
https://console.cloud.google.com/apis/library/photoslibrary.googleapis.com?hl=fr&project=photos-deborah
https://pypi.org/project/google-photos-library-api/
https://towardsdatascience.com/how-to-download-images-from-google-photos-using-python-and-photos-library-api-6f9c1e60a3f3/
https://stackoverflow.com/questions/76307793/what-could-be-causing-my-google-photos-api-script-to-only-retrieve-metadata-for
https://developers.google.com/photos/library/guides/list?hl=en
https://stackoverflow.com/questions/50573196/access-google-photo-api-with-python-using-google-api-python-client
https://learndataanalysis.org/mediaitems-resource-google-photos-api-and-python-part-3/
https://stackoverflow.com/questions/64343536/google-photos-api-issue-response-without-mediaitems
"""