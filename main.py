"""Entry point for the PySide6 desktop application."""

import sys

from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("AI projekat")
        self.resize(800, 500)

        self.message_label = QLabel(
            "PySide6 je spreman. Ovde će se prikazivati sadržaj aplikacije."
        )
        self.message_label.setWordWrap(True)

        self.action_button = QPushButton("Pokreni")
        self.action_button.clicked.connect(self.show_ready_message)

        layout = QVBoxLayout()
        layout.addWidget(self.message_label)
        layout.addWidget(self.action_button)
        layout.addStretch()

        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)
        self.statusBar().showMessage("Spremno")

    def show_ready_message(self) -> None:
        self.message_label.setText(
            "Aplikacija radi. Ovde možemo povezati GUI sa AI modelom."
        )
        self.statusBar().showMessage("Akcija je izvršena", 3000)


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("AI projekat")

    window = MainWindow()
    window.show()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
