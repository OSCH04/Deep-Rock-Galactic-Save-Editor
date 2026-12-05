import sys
from PyQt6.QtWidgets import QApplication
from PyQt6 import QtCore
import ui
from modules import QSSLoader


def self_test(window) -> int:
    """Used by the build: check that data files and icons are bundled. Exit code 0 = ok."""
    missing = [
        v["name"]
        for v in window.guid_dict.values()
        if not QtCore.QFile.exists(f":/overclocks/overclock_icons/{v['name']} {v['class']}.png")
    ]
    if len(window.guid_dict) < 182 or missing:
        print(f"self test failed: {len(window.guid_dict)} overclocks, missing icons: {missing}")
        return 1
    print(f"self test ok: {len(window.guid_dict)} overclocks")
    return 0


app = QApplication([])
window = ui.MainWindow()

# style_file = './style.qss'
# style_sheet = QSSLoader.read_qss_file(style_file)
# window.setStyleSheet(style_sheet)

if "--self-test" in sys.argv:
    sys.exit(self_test(window))

window.show()
app.exec()
