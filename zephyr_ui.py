"""Zephyr premium UI layer: theme, status delegate, live throughput strip, icons, shortcuts, drag and drop."""
from __future__ import annotations
import sys
from typing import Any
from PySide6 import QtCore, QtGui, QtWidgets as W
from PySide6.QtCore import Qt

BG, SURF, RAISED, LINE = "#1B2430", "#212B39", "#283546", "#32404F"
TXT, MUT, ACC, WARN, OK, ERR = "#E9EEF3", "#93A1B1", "#5FD0C8", "#F2B66B", "#7BD88F", "#F27D72"
FONT = '"Segoe UI Variable Text","Segoe UI",sans-serif'
PRIMARY = {"Start Download", "Add to queue", "Start exploring", "Start queue now"}

QSS = f"""
* {{ font-family: {FONT}; font-size: 13px; color: {TXT}; }}
QMainWindow, QDialog, QWidget#content {{ background: {BG}; }}
QLabel {{ background: transparent; }}
QLabel#h1 {{ font-size: 22px; font-weight: 600; }}
QLabel#muted {{ color: {MUT}; font-size: 12px; }}
QLabel#stat {{ font-size: 19px; font-weight: 600; }}
QLabel#empty {{ color: {MUT}; font-size: 14px; }}
QFrame#strip {{ background: {SURF}; border: 1px solid {LINE}; border-radius: 12px; }}
QFrame#sep {{ background: {LINE}; max-width: 1px; }}
QMenuBar {{ background: {BG}; padding: 3px 8px; }}
QMenuBar::item {{ padding: 6px 12px; border-radius: 6px; background: transparent; }}
QMenuBar::item:selected {{ background: {RAISED}; }}
QMenu {{ background: {SURF}; border: 1px solid {LINE}; border-radius: 10px; padding: 6px; }}
QMenu::item {{ padding: 8px 28px 8px 14px; border-radius: 6px; }}
QMenu::item:selected {{ background: rgba(95,208,200,38); }}
QMenu::separator {{ height: 1px; background: {LINE}; margin: 5px 8px; }}
QToolBar {{ background: {SURF}; border: none; border-bottom: 1px solid {LINE}; padding: 6px 12px; spacing: 2px; }}
QToolBar::separator {{ background: {LINE}; width: 1px; margin: 10px 8px; }}
QToolButton {{ background: transparent; border: none; border-radius: 8px; padding: 6px 11px; color: {MUT}; font-size: 11px; }}
QToolButton:hover {{ background: {RAISED}; color: {TXT}; }}
QToolButton:pressed {{ background: {LINE}; }}
QTreeWidget {{ background: {SURF}; border: none; border-right: 1px solid {LINE}; padding: 12px 8px; outline: 0; }}
QTreeWidget::item {{ padding: 8px 8px; border-radius: 8px; margin: 1px 0; color: {MUT}; }}
QTreeWidget::item:hover {{ background: {RAISED}; color: {TXT}; }}
QTreeWidget::item:selected {{ background: rgba(95,208,200,38); color: {TXT}; }}
QTreeWidget::branch, QTreeWidget::branch:selected, QTreeWidget::branch:hover {{ background: transparent; image: none; }}
QTableWidget {{ background: transparent; border: none; outline: 0; selection-background-color: rgba(95,208,200,30); selection-color: {TXT}; }}
QTableWidget::item {{ padding: 0 10px; border: none; }}
QTableWidget::item:hover {{ background: rgba(255,255,255,8); }}
QHeaderView {{ background: transparent; }}
QHeaderView::section {{ background: transparent; color: {MUT}; border: none; border-bottom: 1px solid {LINE}; padding: 10px; font-size: 12px; }}
QLineEdit, QPlainTextEdit, QComboBox, QSpinBox, QTimeEdit {{ background: {SURF}; border: 1px solid {LINE}; border-radius: 8px; padding: 8px 10px; selection-background-color: {ACC}; selection-color: {BG}; }}
QLineEdit:focus, QPlainTextEdit:focus, QComboBox:focus, QSpinBox:focus, QTimeEdit:focus {{ border: 1px solid {ACC}; }}
QComboBox::drop-down {{ border: none; width: 24px; }}
QComboBox QAbstractItemView {{ background: {SURF}; border: 1px solid {LINE}; selection-background-color: rgba(95,208,200,38); outline: 0; }}
QPushButton {{ background: {RAISED}; border: 1px solid {LINE}; border-radius: 8px; padding: 8px 18px; font-weight: 600; }}
QPushButton:hover {{ background: #324257; }}
QPushButton:pressed {{ background: {LINE}; }}
QPushButton:disabled {{ color: #66758a; background: {SURF}; }}
QPushButton:focus {{ border: 1px solid {ACC}; }}
QPushButton[primary="true"] {{ background: {ACC}; border: 1px solid {ACC}; color: {BG}; }}
QPushButton[primary="true"]:hover {{ background: #7ADDD5; }}
QPushButton[primary="true"]:pressed {{ background: #49B8B0; }}
QTabWidget::pane {{ border: 1px solid {LINE}; border-radius: 10px; top: -1px; background: {SURF}; }}
QTabBar::tab {{ padding: 9px 16px; color: {MUT}; background: transparent; border-bottom: 2px solid transparent; }}
QTabBar::tab:hover {{ color: {TXT}; }}
QTabBar::tab:selected {{ color: {TXT}; border-bottom: 2px solid {ACC}; }}
QProgressBar {{ background: {LINE}; border: none; border-radius: 4px; max-height: 8px; text-align: center; color: transparent; }}
QProgressBar::chunk {{ background: {ACC}; border-radius: 4px; }}
QCheckBox {{ spacing: 8px; }}
QCheckBox::indicator {{ width: 18px; height: 18px; border-radius: 5px; border: 1px solid #4A5A6E; background: {SURF}; }}
QCheckBox::indicator:checked {{ background: {ACC}; border-color: {ACC}; }}
QListWidget {{ background: {SURF}; border: 1px solid {LINE}; border-radius: 10px; padding: 4px; outline: 0; }}
QListWidget::item {{ padding: 6px 8px; border-radius: 6px; }}
QListWidget::item:hover {{ background: {RAISED}; }}
QScrollBar:vertical {{ background: transparent; width: 12px; margin: 2px; }}
QScrollBar::handle:vertical {{ background: #3B4A5E; border-radius: 4px; min-height: 36px; margin: 0 2px; }}
QScrollBar::handle:vertical:hover {{ background: #4C5E75; }}
QScrollBar:horizontal {{ background: transparent; height: 12px; margin: 2px; }}
QScrollBar::handle:horizontal {{ background: #3B4A5E; border-radius: 4px; min-width: 36px; margin: 2px 0; }}
QScrollBar::add-line, QScrollBar::sub-line {{ width: 0; height: 0; }}
QScrollBar::add-page, QScrollBar::sub-page {{ background: transparent; }}
QStatusBar {{ background: {SURF}; border-top: 1px solid {LINE}; color: {MUT}; }}
QStatusBar QLabel {{ color: {MUT}; }}
QSplitter::handle {{ background: {LINE}; width: 1px; }}
QToolTip {{ background: {RAISED}; color: {TXT}; border: 1px solid {LINE}; padding: 6px 8px; border-radius: 6px; }}
"""

STATUS_COL = {"Complete": OK, "Error": ERR, "Queued": WARN, "Stopped": MUT, "Waiting": WARN,
              "Preparing...": ACC, "Merging...": ACC, "Downloading": ACC}


def _fmt(n: float) -> str:
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB": return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
        n /= 1024
    return ""


from functools import lru_cache


@lru_cache(maxsize=None)
def icon(name: str, color: str = MUT) -> QtGui.QIcon:
    """Crisp vector line icons drawn in code: no icon font, same look on every system."""
    pm = QtGui.QPixmap(96, 96); pm.fill(Qt.GlobalColor.transparent); p = QtGui.QPainter(pm)
    p.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing); p.scale(4, 4)
    c = QtGui.QColor(color); pen = QtGui.QPen(c, 1.8); pen.setCapStyle(Qt.PenCapStyle.RoundCap); pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    p.setPen(pen); p.setBrush(Qt.BrushStyle.NoBrush); Q = QtCore.QPointF
    pts = lambda a: [Q(a[k], a[k + 1]) for k in range(0, len(a), 2)]
    line = lambda *a: p.drawPolyline(pts(a)); poly = lambda *a: p.drawPolygon(pts(a))
    circ = lambda x, y, r: p.drawEllipse(Q(x, y), r, r); fill = lambda: p.setBrush(c)
    rect = lambda x, y, w, h, r=2: p.drawRoundedRect(QtCore.QRectF(x, y, w, h), r, r)
    n = name
    if n == "add": line(12, 5, 12, 19); line(5, 12, 19, 12)
    elif n == "play": fill(); poly(8, 5, 19, 12, 8, 19)
    elif n == "stop": fill(); rect(6, 6, 12, 12)
    elif n == "pause": fill(); rect(6, 5, 4, 14, 1); rect(14, 5, 4, 14, 1)
    elif n == "trash": line(4, 7, 20, 7); line(9, 7, 9, 4, 15, 4, 15, 7); line(6, 7, 7, 20, 17, 20, 18, 7); line(10, 11, 10, 16); line(14, 11, 14, 16)
    elif n == "check": circ(12, 12, 8); line(8, 12.5, 11, 15.5, 16, 9)
    elif n == "gear":
        import math
        circ(12, 12, 5.5); circ(12, 12, 2)
        for k in range(8):
            a = k * math.pi / 4; line(12 + 5.5 * math.cos(a), 12 + 5.5 * math.sin(a), 12 + 8.5 * math.cos(a), 12 + 8.5 * math.sin(a))
    elif n == "clock": circ(12, 12, 8); line(12, 7, 12, 12, 16, 14)
    elif n == "globe": circ(12, 12, 8); p.drawEllipse(Q(12, 12), 3.6, 8); line(4, 12, 20, 12)
    elif n == "folder": poly(3, 6, 9, 6, 11, 9, 21, 9, 21, 19, 3, 19)
    elif n == "download": line(12, 4, 12, 15); line(7, 10.5, 12, 15.5, 17, 10.5); line(5, 20, 19, 20)
    elif n == "refresh": p.drawArc(QtCore.QRectF(5, 5, 14, 14), 40 * 16, 280 * 16); line(19, 4.5, 19, 9.5, 14, 9.5)
    elif n == "list": line(9, 7, 20, 7); line(9, 12, 20, 12); line(9, 17, 20, 17); fill(); circ(5, 7, 1); circ(5, 12, 1); circ(5, 17, 1)
    elif n == "open": line(14, 4, 20, 4, 20, 10); line(20, 4, 11, 13); line(18, 14, 18, 19, 5, 19, 5, 6, 10, 6)
    elif n == "copy": rect(9, 9, 11, 11); line(6, 15, 4.5, 15, 4.5, 4.5, 15, 4.5, 15, 6)
    elif n == "search": circ(11, 11, 6); line(15.5, 15.5, 20, 20)
    elif n == "close": line(6, 6, 18, 18); line(18, 6, 6, 18)
    elif n == "minus": line(6, 12, 18, 12)
    elif n == "info": circ(12, 12, 8); line(12, 11, 12, 17); fill(); circ(12, 7.6, 1)
    elif n == "speed": p.drawArc(QtCore.QRectF(4, 5, 16, 16), 0, 180 * 16); line(12, 13, 16, 8); line(4, 13, 20, 13)
    elif n == "doc": poly(6, 3, 14, 3, 19, 8, 19, 21, 6, 21); line(9, 13, 16, 13); line(9, 17, 16, 17)
    elif n == "music": line(9, 18, 9, 6, 18, 4, 18, 16); fill(); circ(7, 18, 2); circ(16, 16, 2)
    elif n == "video": rect(3, 6, 13, 12); fill(); poly(16, 10.5, 21, 7, 21, 17, 16, 13.5)
    elif n == "archive": rect(4, 5, 16, 5, 1.5); line(5.5, 10, 5.5, 19, 18.5, 19, 18.5, 10); line(10, 14, 14, 14)
    elif n == "app": rect(4, 4, 16, 16, 3); line(4, 9, 20, 9)
    elif n in ("qplay", "qstop"):
        line(4, 7, 12, 7); line(4, 12, 12, 12); line(4, 17, 12, 17); fill()
        poly(15, 8, 21, 13, 15, 18) if n == "qplay" else rect(15, 9, 6, 8, 1)
    p.end(); return QtGui.QIcon(pm)


CAT_ICONS = {"Compressed": "archive", "Documents": "doc", "Music": "music", "Programs": "app", "Video": "video"}
MENU_ICONS = {"Add new download...": "add", "Add batch download from clipboard": "list", "Site Grabber...": "globe", "Exit": "close",
              "Pause all": "pause", "Delete completed": "check", "Speed limiter...": "speed", "Options...": "gear", "About": "info",
              "Open": "open", "Open folder": "folder", "Resume": "play", "Stop": "stop", "Show progress": "info", "Move to queue": "list",
              "Copy address": "copy", "Redownload": "refresh", "Delete": "trash", "Show": "download", "Quit": "close"}
BTN_ICONS = {"Start Download": "download", "Download Later": "clock", "Cancel": "close", "Open": "open", "Open folder": "folder", "Close": "close",
             "Hide": "minus", "New queue": "add", "Delete queue": "trash", "Start queue now": "play", "Stop queue now": "stop",
             "Start exploring": "globe", "Select all": "check", "Select none": "close", "Add to queue": "add", "Pause": "pause",
             "Resume": "play", "OK": "check"}


def decorate_menu(m: Any) -> None:
    for a in m.actions():
        n = MENU_ICONS.get(a.text().replace("&", ""))
        if n: a.setIcon(icon(n, TXT))
        if a.menu(): decorate_menu(a.menu())


def tree_icon(data: tuple) -> QtGui.QIcon:
    n = CAT_ICONS.get(data[1], "folder") if data[0] == "cat" else {"all": "download", "unf": "refresh", "fin": "check", "anyq": "list", "q": "list"}.get(data[0], "folder")
    return icon(n, MUT)


class StatusDelegate(W.QStyledItemDelegate):
    """Progress track for running downloads, a quiet coloured pill for every other state."""
    def paint(self, p: Any, opt: Any, idx: Any) -> None:
        t = str(idx.data() or ""); r = QtCore.QRectF(opt.rect.adjusted(10, 0, -10, 0))
        p.save(); p.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)
        if opt.state & W.QStyle.StateFlag.State_Selected: p.fillRect(opt.rect, QtGui.QColor(95, 208, 200, 30))
        elif opt.state & W.QStyle.StateFlag.State_MouseOver: p.fillRect(opt.rect, QtGui.QColor(255, 255, 255, 8))
        p.setPen(Qt.PenStyle.NoPen)
        if t.endswith("%"):
            try: pct = max(0.0, min(100.0, float(t[:-1])))
            except ValueError: pct = 0.0
            track = QtCore.QRectF(r.left(), r.center().y() - 3, r.width() - 52, 6)
            p.setBrush(QtGui.QColor(LINE)); p.drawRoundedRect(track, 3, 3)
            p.setBrush(QtGui.QColor(ACC)); p.drawRoundedRect(QtCore.QRectF(track.left(), track.top(), max(6.0, track.width() * pct / 100), 6), 3, 3)
            p.setPen(QtGui.QColor(TXT)); p.drawText(QtCore.QRectF(track.right() + 8, r.top(), 44, r.height()), Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight, f"{pct:.0f}%")
        elif t:
            col = QtGui.QColor(STATUS_COL.get(t, MUT)); w = p.fontMetrics().horizontalAdvance(t) + 22
            pill = QtCore.QRectF(r.left(), r.center().y() - 11, w, 22)
            fill = QtGui.QColor(col); fill.setAlpha(40); p.setBrush(fill); p.drawRoundedRect(pill, 11, 11)
            p.setPen(col); p.drawText(pill, Qt.AlignmentFlag.AlignCenter, t)
        p.restore()


class Spark(W.QWidget):
    def __init__(self) -> None:
        super().__init__(); self.v = [0.0] * 60; self.setMinimumHeight(52)

    def push(self, x: float) -> None:
        self.v = self.v[1:] + [float(x)]; self.update()

    def paintEvent(self, e: Any) -> None:
        p = QtGui.QPainter(self); p.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)
        w, h, m = self.width(), self.height(), max(max(self.v), 1.0)
        pts = [QtCore.QPointF(i * w / (len(self.v) - 1), h - 3 - (x / m) * (h - 8)) for i, x in enumerate(self.v)]
        path = QtGui.QPainterPath(pts[0])
        for q in pts[1:]: path.lineTo(q)
        area = QtGui.QPainterPath(path); area.lineTo(w, h); area.lineTo(0, h); area.closeSubpath()
        p.fillPath(area, QtGui.QColor(95, 208, 200, 36)); p.setPen(QtGui.QPen(QtGui.QColor(ACC), 2)); p.drawPath(path)


def _stat(title: str) -> tuple:
    box = W.QWidget(); l = W.QVBoxLayout(box); l.setContentsMargins(0, 0, 0, 0); l.setSpacing(2)
    t = W.QLabel(title); t.setObjectName("muted"); v = W.QLabel("0"); v.setObjectName("stat"); l.addWidget(t); l.addWidget(v)
    return box, v


def build_content(m: Any) -> W.QWidget:
    c = W.QWidget(); c.setObjectName("content"); v = W.QVBoxLayout(c); v.setContentsMargins(26, 22, 26, 0); v.setSpacing(16)
    head = W.QHBoxLayout(); m.title = W.QLabel("All Downloads"); m.title.setObjectName("h1"); head.addWidget(m.title); head.addStretch()
    m.search = W.QLineEdit(); m.search.setPlaceholderText("Search downloads  (Ctrl+F)"); m.search.setFixedWidth(300); m.search.setClearButtonEnabled(True); m.search.addAction(icon("search", MUT), W.QLineEdit.ActionPosition.LeadingPosition)
    m.search.textChanged.connect(lambda _: m.refresh()); head.addWidget(m.search); v.addLayout(head)
    strip = W.QFrame(); strip.setObjectName("strip"); s = W.QHBoxLayout(strip); s.setContentsMargins(20, 14, 20, 14); s.setSpacing(22)
    box, m.c_speed = _stat("Current speed"); box.setMinimumWidth(130); s.addWidget(box)
    m.spark = Spark(); s.addWidget(m.spark, 1)
    for title, attr in (("Active", "c_act"), ("Queued", "c_que"), ("Completed", "c_done")):
        sep = W.QFrame(); sep.setObjectName("sep"); sep.setFixedHeight(34); s.addWidget(sep)
        b, lab = _stat(title); setattr(m, attr, lab); b.setMinimumWidth(70); s.addWidget(b)
    v.addWidget(strip)
    t = m.table; t.setFrameShape(W.QFrame.Shape.NoFrame); t.setAlternatingRowColors(False); t.setMouseTracking(True)
    t.verticalHeader().setDefaultSectionSize(48); t.horizontalHeader().setHighlightSections(False)
    t.setItemDelegateForColumn(3, StatusDelegate(t))
    hh = t.horizontalHeader(); hh.setStretchLastSection(False); hh.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
    for i, w in enumerate([0, 30, 104, 190, 84, 104, 116, 150]):
        if i == 0: hh.setSectionResizeMode(0, W.QHeaderView.ResizeMode.Stretch)
        else: hh.setSectionResizeMode(i, W.QHeaderView.ResizeMode.Interactive); t.setColumnWidth(i, w)
    t.setWordWrap(False)
    m.stack = W.QStackedWidget(); e = W.QLabel("Nothing here yet.\nPress Ctrl+N to add a link, Ctrl+V to paste one, or drop it on this window.")
    e.setObjectName("empty"); e.setAlignment(Qt.AlignmentFlag.AlignCenter); m.stack.addWidget(e); m.stack.addWidget(t); m.stack.setCurrentIndex(1); v.addWidget(m.stack, 1)
    for key, fn in (("Ctrl+N", lambda: m.add_url()), ("Delete", m.delete), ("Ctrl+F", lambda: (m.search.setFocus(), m.search.selectAll())),
                    ("Ctrl+V", lambda: _paste(m))):
        QtGui.QShortcut(QtGui.QKeySequence(key), m, activated=fn)
    m.setAcceptDrops(True); W.QApplication.instance()._zp.main = m
    return c


def _paste(m: Any) -> None:
    if m.search.hasFocus(): m.search.paste(); return
    for u in W.QApplication.clipboard().text().split():
        if u.startswith("http"): m.add_flow(u)


def fill_toolbar(tb: W.QToolBar, acts: list) -> None:
    by = {t: fn for t, _, fn in acts}
    spec = {"Add URL": ("add", "Add URL", ACC), "Resume": ("play", "Resume", TXT), "Stop": ("stop", "Stop", TXT), "Stop All": ("pause", "Pause all", TXT),
            "Start Queue": ("qplay", "Start queue", WARN), "Stop Queue": ("qstop", "Stop queue", WARN), "Scheduler": ("clock", "Scheduler", WARN),
            "Delete": ("trash", "Delete", ERR), "Delete C.": ("check", "Clear done", MUT), "Grabber": ("globe", "Site grabber", TXT), "Options": ("gear", "Options", MUT)}
    def add(k: str) -> None:
        n, label, col = spec[k]; a = tb.addAction(icon(n, col), label, by[k]); a.setToolTip(label)
    for g in (["Add URL"], ["Resume", "Stop", "Stop All"], ["Start Queue", "Stop Queue", "Scheduler"], ["Delete", "Delete C."], ["Grabber"]):
        for k in g: add(k)
        tb.addSeparator()
    sp = W.QWidget(); sp.setSizePolicy(W.QSizePolicy.Policy.Expanding, W.QSizePolicy.Policy.Preferred); tb.addWidget(sp); add("Options")


def update_stats(m: Any, active: list) -> None:
    sp = sum(i.speed for i in active); items = m.m.items
    m.c_speed.setText(_fmt(sp) + "/s"); m.spark.push(sp); m.c_act.setText(str(len(active)))
    m.c_que.setText(str(sum(i.status == "Queued" for i in items))); m.c_done.setText(str(sum(i.status == "Complete" for i in items)))
    cur = m.tree.currentItem(); m.title.setText(cur.text(0) if cur else "All Downloads")
    m.stack.setCurrentIndex(1 if m.rowids else 0)


def dark_title(w: W.QWidget) -> None:
    if sys.platform != "win32": return
    try:
        import ctypes
        h, a = int(w.winId()), ctypes.windll.dwmapi.DwmSetWindowAttribute
        a(h, 20, ctypes.byref(ctypes.c_int(1)), 4)                      # dark title bar
        a(h, 35, ctypes.byref(ctypes.c_int(0x0030241B)), 4)            # caption colour (BGR of BG)
    except Exception:
        pass


class Polisher(QtCore.QObject):
    main: Any = None

    def eventFilter(self, o: Any, e: Any) -> bool:
        t = e.type(); T = QtCore.QEvent.Type
        if t == T.Show and isinstance(o, (W.QDialog, W.QMainWindow)):
            dark_title(o)
            for b in o.findChildren(W.QPushButton):
                t0 = b.text().replace("&", ""); pri = t0 in PRIMARY
                if pri and not b.property("primary"):
                    b.setProperty("primary", True); b.style().unpolish(b); b.style().polish(b)
                if t0 in BTN_ICONS and b.icon().isNull(): b.setIcon(icon(BTN_ICONS[t0], BG if pri else TXT)); b.setIconSize(QtCore.QSize(16, 16))
        elif o is self.main and t == T.DragEnter and (e.mimeData().hasUrls() or e.mimeData().hasText()):
            e.acceptProposedAction(); return True
        elif o is self.main and t == T.Drop:
            for u in e.mimeData().text().split():
                if u.startswith("http"): self.main.add_flow(u)
            e.acceptProposedAction(); return True
        return False


def apply(app: W.QApplication) -> None:
    app.setStyle("Fusion"); P = QtGui.QPalette; C = QtGui.QColor; pal = P()
    for role, col in ((P.ColorRole.Window, BG), (P.ColorRole.WindowText, TXT), (P.ColorRole.Base, SURF), (P.ColorRole.AlternateBase, RAISED),
                      (P.ColorRole.Text, TXT), (P.ColorRole.Button, RAISED), (P.ColorRole.ButtonText, TXT), (P.ColorRole.Highlight, ACC),
                      (P.ColorRole.HighlightedText, BG), (P.ColorRole.ToolTipBase, RAISED), (P.ColorRole.ToolTipText, TXT)): pal.setColor(role, C(col))
    app.setPalette(pal); app.setStyleSheet(QSS)
    app._zp = Polisher(app); app.installEventFilter(app._zp)
