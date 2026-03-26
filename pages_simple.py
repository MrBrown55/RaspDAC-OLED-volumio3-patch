#!/usr/bin/python
# coding: UTF-8
from __future__ import unicode_literals

FONTS = {
    'small': { 'default':True, 'file':'latin1_5x8_fixed.fnt','size':(5,8) },
    'large': { 'file':'Vintl01_10x16_fixed.fnt', 'size':(10,16) },
}

IMAGES = {}

WIDGETS = {
    'artist': { 'type':'text', 'format':'{0}', 'variables':['artist'], 'font':'small', 'varwidth':True, 'effect':('scroll','left',5,5,20,'onloop',3,80) },
    'title': { 'type':'text', 'format':'{0}', 'variables':['title'], 'font':'small', 'varwidth':True, 'effect':('scroll','left',5,5,20,'onloop',3,80) },
    'time': { 'type':'text', 'format':'{0}', 'variables':['time_formatted'], 'font':'large', 'just':'center', 'varwidth':True, 'size':(80,16) },
}

CANVASES = {
    'play_screen': { 'widgets': [ ('artist',0,0), ('title',0,8) ], 'size':(80,16) },
    'stop_screen': { 'widgets': [ ('time',0,0) ], 'size':(80,16) },
}

SEQUENCES = [
    {
        'name': 'seqPlay',
        'canvases': [ { 'name':'play_screen', 'duration':9999 } ],
        'conditional': "db['state']=='play'"
    },
    {
        'name': 'seqStop',
        'canvases': [ { 'name':'stop_screen', 'duration':9999 } ],
        'conditional': "db['state']!='play'"
    },
]
