"""
qt sample with a dark title bar
"""
import unreal_qt
from unreal_qt.dark_bar import set_dark_title_bar
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

unreal_qt.setup()

w = QWidget()
w.setWindowTitle("Game Exporter")
layout = QVBoxLayout()
w.setLayout(layout)
layout.addWidget(QLabel("this is a test"))
w.setAttribute(Qt.WA_DeleteOnClose, True)

unreal_qt.wrap(w)
set_dark_title_bar(w)
w.show()
