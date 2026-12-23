import threading
from dataclasses import dataclass

import yt_dlp
from gi.repository import GLib, Gtk

from widgets.result_widget import result_box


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


def search(query):
    opts = {"extract_flat": True, "quiet": True, "no_warnings": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"ytsearch10:{query}", download=False)
    return [Track.from_json(e) for e in info["entries"]]


def clear_container(container):
    while child := container.get_first_child():
        container.remove(child)


class SearchPage(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL)

        search_bar = Gtk.Entry(margin_top=12, margin_bottom=12,
                               margin_start=12, margin_end=12,
                               placeholder_text="Search songs and artists..")
        search_bar.connect("activate", self.on_enter)

        self.results = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.results.add_css_class("result-container")
        self.show_message("Results will be displayed here")

        self.append(search_bar)
        self.append(Gtk.ScrolledWindow(child=self.results, vexpand=True))

    def show_message(self, text):
        clear_container(self.results)
        label = Gtk.Label(label=text, vexpand=True)
        label.add_css_class("initial-label")
        self.results.append(label)

    def on_enter(self, entry):
        query = entry.get_text().strip()
        if not query or not entry.get_editable():
            return
        entry.set_editable(False)

        clear_container(self.results)
        spinner = Gtk.Spinner(spinning=True, vexpand=True,
                              halign=Gtk.Align.CENTER,
                              valign=Gtk.Align.CENTER)
        spinner.set_size_request(32, 32)
        self.results.append(spinner)

        threading.Thread(target=self.find_results, args=(query, entry),
                         daemon=True).start()

    def find_results(self, query, entry):
        # Runs in a background thread: no widget changes here
        try:
            tracks = search(query)
        except Exception as error:
            print(error)
            tracks = None
        GLib.idle_add(self.show_results, tracks, entry)

    def show_results(self, tracks, entry):
        entry.set_editable(True)
        if tracks is None:
            self.show_message("Search failed")
        elif not tracks:
            self.show_message("No results")
        else:
            clear_container(self.results)
            for track in tracks:
                self.results.append(result_box(track))