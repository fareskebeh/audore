### CONTEXT ###
'''
- successfully carried out search, but search only displays titles, 
- now creating a class called ResultWidget, which will have a search result tile layout, 
- display the data in this layout, pure frontend work
'''
from gi.repository import Gtk, GLib, Gdk
import threading
import requests

def fetch_thumbnail(url, pic):
    r= requests.get(url, timeout=10)
    if r.content:
        texture = Gdk.Texture.new_from_bytes(GLib.Bytes.new(r.content))
        GLib.idle_add(pic.set_paintable, texture)
    else:
        raise ValueError

def result_box(track):
    main = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
    thumbnail = Gtk.Picture()
    threading.Thread(target=fetch_thumbnail, args=[track.thumbnail, thumbnail], daemon=True).start()
    text_container = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
    title = Gtk.Label(label=track.title)
    channel = Gtk.Label(label=track.channel)
    
    title.set_valign(Gtk.Align.START); title.set_halign(Gtk.Align.START)
    channel.set_valign(Gtk.Align.START); channel.set_halign(Gtk.Align.START)
    

    #arbitraryy styling goes here
    main.set_cursor_from_name('pointer')
    title.set_wrap(True)
    
    thumbnail.set_size_request(140, 78)
    thumbnail.set_halign(Gtk.Align.START)
    thumbnail.set_hexpand(False)
    thumbnail.set_margin_end(16)

    #css class setting goes here
    main.add_css_class('result-box')
    title.add_css_class('result-title')
    channel.add_css_class('result-channel')
    thumbnail.add_css_class('result-thumbnail')

    main.append(thumbnail)
    main.append(text_container)
    text_container.append(title)
    text_container.append(channel)
    return main