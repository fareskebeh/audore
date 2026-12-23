### CONTEXT ###
'''
- successfully carried out search, but search only displays titles, 
- now creating a class called ResultWidget, which will have a search result tile layout, 
- display the data in this layout, pure frontend work
'''
from gi.repository import GLib, Gtk

class ResultWidget (Gtk.Box):
    def __init__(self, track):
        super().__init__(spacing=8)
        self.track=track
        self.append(Gtk.label(label=track.title))