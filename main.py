import threading
import sys
import gi
import requests
import subprocess
from dataclasses import dataclass
from widgets.result_widget import result_box
import yt_dlp
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gtk, GLib, Gdk
import json
from urllib.parse import quote



def clear_container(container):
    while child := container.get_first_child():
                container.remove(child)

def find_results(q, container, entry):
    container.set_orientation(Gtk.Orientation.VERTICAL)
    result = search(q)
    if result or not result:
        entry.set_editable(True)
        entry.set_sensitive(True)

    def show_results(container, tracks):
        clear_container(container)
        for t in tracks:
            container.append(result_box(t))

    GLib.idle_add(show_results, container, result)

@dataclass
class Track:
    id: str
    title: str
    channel: str
    duration: int
    thumbnail: str

    @classmethod
    def from_json(cls, d):
        return cls(d["id"], d["title"], d.get("channel", ""),
                   int(d.get("duration") or 0),
                   d["thumbnails"][-1]["url"])

#yt-dlp command to search: yt-dlp "ytsearch10:claude code skills" --dump-json --flat-playlist --no-warnings
# def search(query: str):
#     r= subprocess.run(['yt-dlp', f"ytsearch10: {query}", '--dump-json', '--flat-playlist', '--no-warnings'], capture_output=True, text=True)
#     tracks = [Track.from_json(json.loads(line)) for line in r.stdout.splitlines()]
#     return tracks


def search(query):
    opts = {"extract_flat": True, "quiet": True, "no_warnings": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"ytsearch10:{query}", download=False)
    return [Track.from_json(e) for e in info["entries"]]

def update_ui(res):
    print(res)


#res = search('michael Jackson')

#print(res[0].title)

class App(Adw.Application):
    
    def __init__(self):
        super().__init__(application_id="com.fareskebeh.audore")

    def do_activate(self):
        css = Gtk.CssProvider()
        css.load_from_path("styles.css")
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(), css,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
        win = self.props.active_window
        if not win:
            win = Adw.ApplicationWindow(application=self, title="Audore")
            win.set_default_size(800, 600)

            box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
            box.append(Adw.HeaderBar())
            
            #set initial
            result_container = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
            result_container.set_halign(Gtk.Align.START)
            result_container.set_valign(Gtk.Align.START)
            result_container.set_hexpand(True)
            result_container.set_vexpand(True)

            result_container.add_css_class('result-container')

            initial_label=Gtk.Label(label='Results will be displayed here')
            initial_label.add_css_class('initial-label')

            result_container.append(initial_label)


            
            def on_enter(entry):
                entry.set_editable(False)
                entry.set_sensitive(False)    

                q= entry.get_text()
                if q:
                    clear_container(result_container)
                    result_container.append(Gtk.Label(label='Searching...'))
                    threading.Thread(target=find_results, args=(entry.get_text(), result_container, entry), daemon=True).start()
                    
            entry= Gtk.Entry(margin_top=12, margin_bottom=12, margin_start=12, margin_end=12, placeholder_text='Search songs and artists..')
            entry.connect("activate", on_enter)
            box.append(entry)

            scroller = Gtk.ScrolledWindow(vexpand=True)
            scroller.set_child(result_container)
            box.append(scroller)
            
            win.set_content(box)

        win.present()


sys.exit(App().run(sys.argv))
