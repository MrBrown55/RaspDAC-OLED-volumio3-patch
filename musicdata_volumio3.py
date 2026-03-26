#!/usr/bin/python
# coding: UTF-8
# musicdata service for Volumio 3 using REST API
from __future__ import unicode_literals
import json, threading, logging, time, sys, requests
import musicdata

class musicdata_volumio3(musicdata.musicdata):
    def __init__(self, q, server=u'localhost', port=3000, exitapp=[False]):
        super(musicdata_volumio3, self).__init__(q)
        self.server = server
        self.port = port
        self.exitapp = exitapp
        self.musicdata_lock = threading.Lock()
        logging.info(u"Volumio3 source initialized")
        
        data_t = threading.Thread(target=self.run)
        data_t.daemon = True
        data_t.start()

    def run(self):
        logging.debug(u"Volumio 3 REST musicdata service starting")
        url = "http://{0}:{1}/api/v1/getState".format(self.server, self.port)
        
        while not self.exitapp[0]:
            try:
                r = requests.get(url, timeout=5)
                state = r.json()
                
                with self.musicdata_lock:
                    self.musicdata[u'state'] = state.get('status', 'stop')
                    self.musicdata[u'artist'] = state.get('artist', u'')
                    self.musicdata[u'title'] = state.get('title', u'')
                    self.musicdata[u'album'] = state.get('album', u'')
                    self.musicdata[u'volume'] = state.get('volume', 0)
                    self.musicdata[u'duration'] = state.get('duration', 0)
                    self.musicdata[u'current'] = state.get('seek', 0) / 1000 if state.get('seek') else 0
                    self.musicdata[u'bitrate'] = state.get('bitdepth', u'')
                    self.musicdata[u'samplerate'] = state.get('samplerate', u'')
                    self.musicdata[u'type'] = state.get('trackType', u'')
                    self.musicdata[u'channels'] = state.get('channels', 2)
                    self.musicdata[u'stream'] = u'webradio' if state.get('service') == u'webradio' else u''
                    
                self.sendUpdate()
                
            except Exception as e:
                logging.debug(u"Volumio REST error: {0}".format(e))
            
            time.sleep(1)
