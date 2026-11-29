APP_STYLE = """
QWidget {
    color: #202B3C;
    font-family: "Inter", "Segoe UI", sans-serif;
    font-size: 14px;
}
QWidget#Page, QMainWindow {
    background-color: #F3F5F9;
}
QFrame#Card {
    background-color: #FFFFFF;
    border: 1px solid #E1E6EE;
    border-radius: 16px;
}
QLabel#PageTitle {
    color: #1D2A3D;
    font-size: 28px;
    font-weight: 700;
}
QLabel#CardTitle {
    color: #25334A;
    font-size: 17px;
    font-weight: 700;
}
QLabel#SectionTitle {
    color: #34435B;
    font-size: 13px;
    font-weight: 700;
}
QLabel#MutedLabel, QLabel#StatLabel {
    color: #718096;
    font-size: 13px;
}
QLabel#StatValue {
    color: #26344B;
    font-weight: 700;
}
QLabel#ModeLabel {
    color: #718096;
    font-size: 12px;
    font-weight: 700;
}
QLabel#ActivePlayer {
    color: #263954;
    background-color: #EDF2FC;
    border: 1px solid #DDE6F8;
    border-radius: 10px;
    padding: 11px;
    font-size: 14px;
    font-weight: 700;
}
QFrame#BlackMarker {
    background-color: #202631;
    border: 1px solid #202631;
    border-radius: 6px;
}
QFrame#WhiteMarker {
    background-color: #FFFFFF;
    border: 1px solid #687386;
    border-radius: 6px;
}
QFrame#Divider {
    color: #E8ECF2;
}
QLabel#ResultBanner {
    color: #274D36;
    background-color: #E9F5EC;
    border: 1px solid #CAE5D0;
    border-radius: 10px;
    padding: 10px;
    font-weight: 700;
}
QComboBox, QSpinBox {
    min-height: 38px;
    color: #26344B;
    background-color: #FFFFFF;
    border: 1px solid #D7DEE8;
    border-radius: 8px;
    padding: 2px 10px;
}
QComboBox:focus, QSpinBox:focus {
    border: 1px solid #6483C7;
}
QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    selection-background-color: #E8EEFA;
    selection-color: #26344B;
}
QPushButton#PrimaryButton {
    color: #FFFFFF;
    background-color: #355DA8;
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
    font-size: 15px;
    font-weight: 700;
}
QPushButton#PrimaryButton:hover {
    background-color: #2D4F91;
}
QPushButton#SecondaryButton {
    color: #355DA8;
    background-color: #FFFFFF;
    border: 1px solid #D3DDED;
    border-radius: 9px;
    padding: 9px 16px;
    font-weight: 700;
}
QPushButton#SecondaryButton:hover {
    background-color: #F3F6FC;
}
QScrollArea#BoardScroll {
    background-color: #F8F9FC;
    border: 1px solid #E7EBF1;
    border-radius: 10px;
}
QWidget#BoardWidget {
    background-color: #F8F9FC;
}
QScrollBar:vertical {
    width: 10px;
    background: #F3F5F9;
    margin: 2px;
}
QScrollBar::handle:vertical {
    background: #CBD3E0;
    border-radius: 5px;
    min-height: 24px;
}
QScrollBar:horizontal {
    height: 10px;
    background: #F3F5F9;
    margin: 2px;
}
QScrollBar::handle:horizontal {
    background: #CBD3E0;
    border-radius: 5px;
    min-width: 24px;
}
"""
