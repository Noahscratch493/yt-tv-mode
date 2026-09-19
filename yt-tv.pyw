import sys
import os
from PyQt5.QtCore import QUrl
from PyQt5.QtGui import QIcon
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtWidgets import QApplication

if __name__ == "__main__":
    app = QApplication(sys.argv)

    web = QWebEngineView()

    # Get the directory this script is in
    script_dir = os.path.dirname(os.path.abspath(__file__))
    icon_path = os.path.join(script_dir, "youtube.ico")

    # Set application/window icon
    app.setWindowIcon(QIcon(icon_path))
    web.setWindowIcon(QIcon(icon_path))

    # Wii U user agent for YouTube TV
    web.page().profile().setHttpUserAgent(
        "Mozilla/5.0 (Nintendo WiiU) AppleWebKit/536.28 "
        "(KHTML, like Gecko) NX/3.0.3.12.15 "
        "NintendoBrowser/4.1.1.9601.EU"
    )

    # Load YouTube TV
    web.load(QUrl("https://youtube.com/tv"))

    # Window title
    web.setWindowTitle("YouTube - TV Mode")

    # Start in fullscreen
    web.showFullScreen()

    sys.exit(app.exec_())
