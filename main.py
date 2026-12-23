import threading
import sys
import gi
import requests
import subprocess
from dataclasses import dataclass
from widgets.result_widget import ResultWidget


gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gtk, GLib, Gdk
import json

def find_results(q, label):
    result = search(q)
    GLib.idle_add(label.set_label, '\n'.join(t.title for t in result))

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
def search(query: str):
    r= subprocess.run(['yt-dlp', f"ytsearch10: {query}", '--dump-json', '--flat-playlist', '--no-warnings'], capture_output=True, text=True)
    tracks = [Track.from_json(json.loads(line)) for line in r.stdout.splitlines()]
    return tracks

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
            result_container.set_halign(Gtk.Align.CENTER)
            result_container.set_valign(Gtk.Align.CENTER)
            result_container.set_hexpand(True)
            result_container.set_vexpand(True)


            initial_label=Gtk.Label(label='Results will be displayed here')
            initial_label.add_css_class('initial-label')

            result_container.append(initial_label)


            
            def on_enter(entry):
                    q= entry.get_text()
                    if q:
                        result_container.set_label('Searching...')
                        threading.Thread(target=find_results, args=(entry.get_text(), result_container), daemon=True).start()

            entry= Gtk.Entry(margin_top=12, margin_bottom=12, margin_start=12, margin_end=12, placeholder_text='Search songs and artists..')
            entry.connect("activate", on_enter)
            box.append(entry)
            box.append(result_container)
            
            win.set_content(box)

        win.present()


sys.exit(App().run(sys.argv))
