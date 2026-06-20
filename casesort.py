from gi.repository import GObject, Gtk, Xed

MENU_PATH = "/MenuBar/EditMenu/EditOps_4"

class CaseSortPlugin(GObject.Object, Xed.WindowActivatable):
    __gtype_name__ = "CaseSortPlugin"

    window = GObject.property(type=Xed.Window)

    def __init__(self):
        GObject.Object.__init__(self)

    def do_activate(self):
        self._insert_menu()

    def _insert_menu(self):
        manager = self.window.get_ui_manager()

        self._action_group = Gtk.ActionGroup(name="XedCaseSortPluginActions")
        self._action_group.add_actions([
            ("CaseSortAction", None, "Sort Lines (Case Sensitive)", None,
             "Sort selected lines case-sensitively (uppercase before lowercase)",
             lambda w: self._sort(w))
        ])

        manager.insert_action_group(self._action_group)

        self._ui_id = manager.new_merge_id()
        manager.add_ui(self._ui_id, MENU_PATH,
                       "CaseSortAction", "CaseSortAction",
                       Gtk.UIManagerItemType.MENUITEM, False)

    def do_update_state(self):
        self._action_group.set_sensitive(self.window.get_active_document() is not None)

    def do_deactivate(self):
        manager = self.window.get_ui_manager()
        manager.remove_ui(self._ui_id)
        manager.remove_action_group(self._action_group)
        manager.ensure_update()

    def _sort(self, w):
        doc = self.window.get_active_document()
        if doc is None:
            return

        try:
            start, end = doc.get_selection_bounds()
            # expand to full lines
            start.set_line_offset(0)
            if not end.starts_line():
                end.forward_to_line_end()
        except ValueError:
            start = doc.get_start_iter()
            end = doc.get_end_iter()

        text = doc.get_text(start, end, False)
        lines = text.splitlines()

        # Case-sensitive sort: uppercase letters (A-Z) sort before lowercase (a-z)
        # because their ASCII/Unicode code points are lower.
        sorted_lines = sorted(lines)

        doc.begin_user_action()
        doc.delete(start, end)
        doc.insert(start, "\n".join(sorted_lines))
        doc.end_user_action()
