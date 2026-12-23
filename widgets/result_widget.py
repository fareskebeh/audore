### CONTEXT ###
'''
- successfully carried out search, but search only displays titles, 
- now creating a class called ResultWidget, which will have a search result tile layout, 
- display the data in this layout, pure frontend work
'''
from gi.repository import Gtk

def result_box(track):
    main = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
    text_container = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
    title = Gtk.Label(label=track.title)
    channel = Gtk.Label(label=track.channel)
    
    title.set_valign(Gtk.Align.START); title.set_halign(Gtk.Align.START)
    channel.set_valign(Gtk.Align.START); channel.set_halign(Gtk.Align.START)
    

    #arbitraryy styling goes here
    main.set_cursor_from_name('pointer')
    title.set_wrap(True)

    #css class setting goes here
    main.add_css_class('result-box')
    title.add_css_class('result-title')
    channel.add_css_class('result-channel')

    main.append(text_container)
    text_container.append(title)
    text_container.append(channel)
    return main