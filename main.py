import sys
from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gdk, Gtk

from pages.search_page import SearchPage


class App(Adw.Application):
    def __init__(self):
        super().__init__(application_id="com.fareskebeh.audore")

    def do_activate(self):
        win = self.props.active_window
        if not win:
            css = Gtk.CssProvider()
            css.load_from_path(str(Path(__file__).with_name("styles.css")))
            Gtk.StyleContext.add_provider_for_display(
                Gdk.Display.get_default(), css,
                Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)

            win = Adw.ApplicationWindow(application=self, title="Audore")
            win.set_default_size(800, 600)

            stack = Gtk.Stack(vexpand=True)
            stack.add_named(SearchPage(), "search")

            back_button = Gtk.Button(icon_name="go-previous-symbolic")
            back_button.add_css_class("back-button")
            back_button.set_cursor_from_name("pointer")
            back_button.connect("clicked", lambda _: stack.set_visible_child_name("search"))

            header = Adw.HeaderBar()
            header.pack_start(back_button)

            box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
            box.append(header)
            box.append(stack)
            win.set_content(box)

        win.present()


sys.exit(App().run(sys.argv))