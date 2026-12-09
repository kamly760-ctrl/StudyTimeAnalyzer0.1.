"""Student Study-Time Performance Analyzer - desktop app (PySide6)
Infinity Calculus Team | Calculus Level One | Data Science mini-project
Run:  pip install -r requirements.txt  then  python main.py   (or double-click run.bat)
Made by Infinity Team.  Fonts bundled in /fonts: Montserrat and Tajawal (SIL Open Font License).
"""
import sys, os, glob, math
from PySide6.QtCore import Qt, QTimer, QPointF, QRectF, QElapsedTimer, QVariantAnimation, QEasingCurve
from PySide6.QtGui import (QPainter, QPainterPath, QPen, QColor, QLinearGradient, QRadialGradient, QFont,
                           QFontDatabase, QFontMetrics, QBrush, QTransform, QPolygonF, QIcon, QPixmap, QImage)
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QSlider, QPushButton,
                               QFrame, QButtonGroup, QDialog, QTextBrowser, QTableWidget, QTableWidgetItem,
                               QHeaderView, QAbstractItemView)

CREDIT = "Made by Infinity Team"

# ---------- Model (given, simulated educational data) ----------
A, B, C = -2, 16, 35
XMIN, XMAX = 0.0, 7.0
f = lambda x: A * x * x + B * x + C       # y(x)  = -2x^2 + 16x + 35
df = lambda x: 2 * A * x + B              # y'(x) = -4x + 16
XS = -B / (2 * A)                         # y'(x) = 0  ->  x = 4
YS = f(XS)                                # 67

VOID, VIOLET, ORCHID, LAV, GHOST = "#080814", "#7C3AED", "#A855F7", "#C4B5FD", "#E8E8FF"
GOLD, SKY = "#FFD166", "#93C5FD"


def res(*p):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, *p)


def P(x):
    return f"<p>{x}</p>"


def M(x):                                   # math line: always left-to-right, on its own line
    return f'<p dir="ltr" align="right" style="color:{LAV}">{x}</p>'


T = {
    "en": {
        "title": "Student Study-Time Performance Analyzer", "team": "Team",
        "tags": ["Data Science", "Calculus Level One", "Simulated data"],
        "in_title": "Study time", "unit": "h", "lo": "0 h", "hi": "7 h", "quick": "Quick picks",
        "model_title": "The model",
        "note": "x = study time (hours), y = modeled practice score (out of 100).",
        "calc": "Calculate",
        "c1": "Predicted score", "c1s": "out of 100", "c2": "Rate of change y′(x)", "c2s": "points per extra hour",
        "c3": "Best study time", "c3s": "max score {y}", "hrs": "h",
        "chart_title": "Predicted score vs study time", "leg": ["y(x)", "tangent", "your x", "peak"],
        "zones": ["Rising", "Falling"], "xl": "Study time (hours)", "yl": "Predicted score",
        "tip": ["x = {x} h", "score {y}", "slope {d}"], "pill_sel": "x = {x} h · {y}", "pill_peak": "Peak · {x} h · {y}",
        "hint_chart": "Press Calculate to mark your study time", "banner_hint": "Press Calculate to see the interpretation.",
        "st_up": "Rising", "st_peak": "At peak", "st_down": "Falling",
        "peak": "At {x} h you are at the peak of the model: more hours would not raise the predicted score.",
        "up": "At {x} h each extra hour adds about {d} points. The model still rises until {s} h.",
        "down": "At {x} h you are past the peak: each extra hour lowers the predicted score by about {d} points.",
        "disc": "Educational model only. Simulated values, not a real academic or psychological guarantee. "
                "Real scores depend on sleep, study quality, difficulty and more.",
        "steps_btn": "Calculus steps", "data_btn": "Sample data", "close": "Close",
        "steps_title": "Calculus steps", "data_title": "Sample data (simulated)",
        "s": ["<b>1. Differentiate:</b> y′(x) = −4x + 16",
              "<b>2. Rate of change at x = 2:</b> y′(2) = −4(2) + 16 = 8, about 8 extra points per extra hour.",
              "<b>3. Stationary point:</b> y′(x) = 0, so −4x + 16 = 0 and x = 4",
              "<b>4. Classify:</b> y″(x) = −4 &lt; 0, the curve bends downward, so x = 4 is a <b>maximum</b>.",
              "<b>5. Maximum value:</b> y(4) = −2(16) + 64 + 35 = 67",
              "<b>Limitation:</b> a quadratic fits only a limited range. At x = 10 the model gives y = −5, "
              "which is impossible, so we stay inside 0 to 7 hours."],
        "cols": ["x (hours)", "y (modeled score)", "y′ (rate)"],
    },
    "ar": {
        "title": "محلل أداء الطالب حسب وقت المذاكرة", "team": "الفريق",
        "tags": ["علم البيانات", "كالكولس المستوى الأول", "بيانات محاكاة"],
        "in_title": "وقت المذاكرة", "unit": "ساعة", "lo": "0", "hi": "7 ساعات", "quick": "اختيارات سريعة",
        "model_title": "النموذج الرياضي",
        "note": "وقت المذاكرة (x) بالساعات، والدرجة المتوقعة في التدريب (y) من 100.",
        "calc": "احسب",
        "c1": "الدرجة المتوقعة", "c1s": "من 100", "c2": "معدل التغير y′(x)", "c2s": "درجة لكل ساعة إضافية",
        "c3": "أفضل وقت مذاكرة", "c3s": "أعلى درجة {y}", "hrs": "ساعات",
        "chart_title": "الدرجة المتوقعة مقابل وقت المذاكرة", "leg": ["y(x)", "المماس", "اختيارك", "القمة"],
        "zones": ["صاعد", "هابط"], "xl": "وقت المذاكرة (ساعات)", "yl": "الدرجة المتوقعة",
        "tip": ["الوقت {x} ساعة", "الدرجة {y}", "الميل {d}"], "pill_sel": "{x} ساعة · {y}", "pill_peak": "القمة · {x} ساعات · {y}",
        "hint_chart": "اضغط احسب لتحديد وقت مذاكرتك", "banner_hint": "اضغط احسب لعرض التفسير.",
        "st_up": "صاعد", "st_peak": "عند القمة", "st_down": "هابط",
        "peak": "عند {x} ساعات أنت عند قمة النموذج: زيادة الساعات لن ترفع الدرجة المتوقعة.",
        "up": "عند {x} ساعات كل ساعة إضافية تزيد الدرجة حوالي {d} درجة. النموذج يظل صاعدًا حتى {s} ساعات.",
        "down": "عند {x} ساعات تجاوزت القمة: كل ساعة إضافية تقلل الدرجة المتوقعة حوالي {d} درجة.",
        "disc": "نموذج تعليمي فقط. قيم محاكاة وليست ضمانًا أكاديميًا أو نفسيًا حقيقيًا. "
                "الدرجات الفعلية تعتمد على النوم وجودة المذاكرة وصعوبة المادة وعوامل أخرى.",
        "steps_btn": "خطوات الكالكولس", "data_btn": "بيانات العينة", "close": "إغلاق",
        "steps_title": "خطوات الكالكولس", "data_title": "بيانات العينة (محاكاة)",
        "s": [P("<b>1. الاشتقاق:</b>") + M("y′(x) = −4x + 16"),
              P("<b>2. معدل التغير عند الساعة الثانية:</b>") + M("y′(2) = −4(2) + 16 = 8")
              + P("أي حوالي 8 درجات لكل ساعة إضافية."),
              P("<b>3. النقطة الحرجة:</b> نساوي المشتقة بالصفر.") + M("y′(x) = 0  →  −4x + 16 = 0  →  x = 4"),
              P("<b>4. التصنيف:</b> المشتقة الثانية سالبة، فالمنحنى مقعر لأسفل.") + M("y″(x) = −4 &lt; 0")
              + P("إذن النقطة عند 4 ساعات هي <b>نقطة عظمى</b>."),
              P("<b>5. القيمة العظمى:</b>") + M("y(4) = −2(16) + 64 + 35 = 67"),
              P("<b>القيد:</b> الدالة التربيعية تصلح لمدى محدود فقط. عند 10 ساعات تعطي درجة سالبة وهذا مستحيل، "
                "لذلك نبقى بين 0 و 7 ساعات.") + M("y(10) = −5")],
        "cols": ["x (ساعات)", "y (الدرجة المتوقعة)", "y′ (المعدل)"],
    },
}


def fmt(n):
    return f"{round(n * 10) / 10:g}"


def sgn(n):
    return f"{'+' if n >= 0 else '−'}{abs(n):.1f}"


# ---------- Brand drawing ----------
def inf_path(cx, cy, s):
    p = QPainterPath(QPointF(22, 35))
    p.cubicTo(22, 12, 48, 12, 60, 35)
    p.cubicTo(72, 58, 98, 58, 98, 35)
    p.cubicTo(98, 12, 72, 12, 60, 35)
    p.cubicTo(48, 58, 22, 58, 22, 35)
    tr = QTransform()
    tr.translate(cx, cy)
    tr.scale(s, s)
    tr.translate(-60, -35)
    return tr.map(p)


def brand_pen(cx, cy, s, width):
    g = QLinearGradient(cx - 40 * s, cy, cx + 40 * s, cy)
    g.setColorAt(0, QColor(LAV))
    g.setColorAt(1, QColor(VIOLET))
    pen = QPen(QBrush(g), width)
    pen.setCapStyle(Qt.RoundCap)
    return pen


def icon_image(size=256):
    """App icon: glowing infinity on a dark violet rounded tile."""
    img = QImage(size, size, QImage.Format_ARGB32)
    img.fill(Qt.transparent)
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    r = size * 0.22
    bg = QLinearGradient(0, 0, size, size)
    bg.setColorAt(0, QColor("#2a1065"))
    bg.setColorAt(1, QColor("#0d0a24"))
    p.setPen(Qt.NoPen)
    p.setBrush(QBrush(bg))
    p.drawRoundedRect(QRectF(0, 0, size, size), r, r)
    glow = QRadialGradient(size / 2, size * 0.45, size * 0.55)
    glow.setColorAt(0, QColor(168, 85, 247, 95))
    glow.setColorAt(1, QColor(168, 85, 247, 0))
    p.setBrush(QBrush(glow))
    p.drawRoundedRect(QRectF(0, 0, size, size), r, r)
    c, s = size / 2, size / 111.7
    path = inf_path(c, c, s)
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(QColor(124, 58, 237, 90), 17 * s, Qt.SolidLine, Qt.RoundCap))
    p.drawPath(path)
    p.setPen(brand_pen(c, c, s, 10 * s))
    p.drawPath(path)
    if size >= 64:
        p.save()
        p.translate(c, c)
        p.rotate(-8)
        orbit = QColor(ORCHID)
        orbit.setAlpha(190)
        p.setPen(QPen(orbit, 1.3 * s))
        p.drawEllipse(QPointF(0, 0), 41 * s, 15 * s)
        p.restore()
    p.end()
    return img


def make_icon():
    return QIcon(QPixmap.fromImage(icon_image(256)))


class Logo(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(76, 46)

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        cx, cy, s = 38, 23, 0.6
        p.setPen(brand_pen(cx, cy, s, 8 * s))
        p.drawPath(inf_path(cx, cy, s))
        p.save()
        p.translate(cx, cy)
        p.rotate(-8)
        orbit = QColor(ORCHID)
        orbit.setAlpha(170)
        p.setPen(QPen(orbit, 1))
        p.drawEllipse(QPointF(0, 0), 34, 12)
        p.restore()


class Splash(QWidget):
    """Logo draws itself, name rises, bar fills, then the screen fades out (about 3.7 s)."""

    def __init__(self, parent):
        super().__init__(parent)
        self.clock = QElapsedTimer()
        self.clock.start()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(16)

    def tick(self):
        if self.clock.elapsed() > 3750:
            self.timer.stop()
            self.parent().splash = None
            self.hide()
            self.deleteLater()
        else:
            self.update()

    def paintEvent(self, _):
        ms = self.clock.elapsed()
        w, h = self.width(), self.height()
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        fade = 1.0 if ms < 3000 else max(0.0, 1 - (ms - 3000) / 700)
        p.setOpacity(fade)
        bg = QRadialGradient(w / 2, h * 0.4, max(w, h) * 0.7)
        bg.setColorAt(0, QColor("#2a1065"))
        bg.setColorAt(1, QColor(VOID))
        p.fillRect(self.rect(), bg)
        cx, cy, s = w / 2, h / 2 - 70, 2.3
        prog = min(1.0, max(0.0, (ms - 200) / 1700))
        prog = 1 - (1 - prog) ** 3
        path = inf_path(cx, cy, s)
        length, width = path.length(), 7 * s
        for wd, col in ((width * 2.4, QColor(124, 58, 237, 60)), (width, None)):
            pen = QPen(col, wd) if col else brand_pen(cx, cy, s, wd)
            pen.setCapStyle(Qt.FlatCap)
            pen.setDashPattern([length / wd, length / wd])
            pen.setDashOffset(length * (1 - prog) / wd)
            p.setPen(pen)
            p.drawPath(path)

        def text(txt, y, size, weight, color, spacing, start):
            a = min(1.0, max(0.0, (ms - start) / 800))
            p.setOpacity(fade * a)
            font = QFont("Montserrat", size)
            font.setWeight(weight)
            font.setLetterSpacing(QFont.AbsoluteSpacing, spacing)
            p.setFont(font)
            p.setPen(QColor(color))
            p.drawText(QRectF(0, y + (1 - a) * 10, w, 60), Qt.AlignHCenter | Qt.AlignTop, txt)

        text("INFINITY", cy + 80, 34, QFont.ExtraBold, "#F3EEFF", 6, 1200)
        text("CALCULUS TEAM", cy + 135, 11, QFont.Bold, ORCHID, 9, 1500)
        text("GO BEYOND LIMITS", cy + 190, 10, QFont.Medium, LAV, 6, 1900)
        p.setOpacity(fade)
        bw, by = 220, cy + 235
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(196, 181, 253, 50))
        p.drawRoundedRect(QRectF(w / 2 - bw / 2, by, bw, 3), 1.5, 1.5)
        gr = QLinearGradient(w / 2 - bw / 2, 0, w / 2 + bw / 2, 0)
        gr.setColorAt(0, QColor(VIOLET))
        gr.setColorAt(1, QColor(ORCHID))
        p.setBrush(QBrush(gr))
        p.drawRoundedRect(QRectF(w / 2 - bw / 2, by, bw * min(1.0, max(0.0, (ms - 300) / 2600)), 3), 1.5, 1.5)


# ---------- Chart ----------
class Plot(QWidget):
    """Interactive chart: area under y(x), rising/falling zones, tangent, chosen point, peak, hover tooltip."""
    Y0, Y1 = 25, 75

    def __init__(self):
        super().__init__()
        self.setMinimumHeight(290)
        self.setMouseTracking(True)
        self.setLayoutDirection(Qt.LeftToRight)
        self.px = None
        self.hover = None          # (mouse QPointF, x value)
        self.t, self.fam = {}, "Montserrat"
        self.anim = QVariantAnimation(self)
        self.anim.setDuration(550)
        self.anim.setEasingCurve(QEasingCurve.OutCubic)
        self.anim.valueChanged.connect(self._tick)

    def _tick(self, v):
        self.px = float(v)
        self.update()

    def set_x(self, x, animate):
        self.anim.stop()
        if animate:
            self.anim.setStartValue(self.px if self.px is not None else XMIN)
            self.anim.setEndValue(float(x))
            self.anim.start()
        else:
            self.px = float(x)
            self.update()

    def _geo(self):
        W, H = self.width(), self.height()
        L, R, Tp, Bt = 58, 22, 20, 52
        X = lambda v: L + (v - XMIN) / (XMAX - XMIN) * (W - L - R)
        Y = lambda v: H - Bt - (v - self.Y0) / (self.Y1 - self.Y0) * (H - Bt - Tp)
        return W, H, L, R, Tp, Bt, X, Y

    def mouseMoveEvent(self, e):
        W, H, L, R, Tp, Bt, X, Y = self._geo()
        pos = e.position()
        if L <= pos.x() <= W - R and Tp <= pos.y() <= H - Bt:
            self.hover = (pos, XMIN + (pos.x() - L) / (W - L - R) * (XMAX - XMIN))
        else:
            self.hover = None
        self.update()

    def leaveEvent(self, _):
        self.hover = None
        self.update()

    def _font(self, size, weight=QFont.Medium):
        fnt = QFont(self.fam, size)
        fnt.setWeight(weight)
        return fnt

    def _pill(self, p, text, cx, cy, fg, bg, size=9):
        fnt = self._font(size, QFont.Bold)
        p.setFont(fnt)
        fm = QFontMetrics(fnt)
        w, h = fm.horizontalAdvance(text) + 22, fm.height() + 8
        r = QRectF(cx - w / 2, cy - h / 2, w, h)
        r.moveLeft(max(6, min(r.left(), self.width() - w - 6)))
        p.setPen(Qt.NoPen)
        p.setBrush(bg)
        p.drawRoundedRect(r, h / 2, h / 2)
        p.setPen(QColor(fg))
        p.drawText(r, Qt.AlignCenter, text)

    def paintEvent(self, _):
        t = self.t
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        W, H, L, R, Tp, Bt, X, Y = self._geo()
        area = QRectF(L, Tp, W - L - R, H - Bt - Tp)
        zx = X(XS)

        # zones: rising / falling
        p.fillRect(QRectF(L, Tp, zx - L, area.height()), QColor(124, 58, 237, 24))
        p.fillRect(QRectF(zx, Tp, W - R - zx, area.height()), QColor(147, 197, 253, 12))
        p.setFont(self._font(9, QFont.Bold))
        p.setPen(QColor(168, 85, 247, 200))
        p.drawText(QRectF(L, Tp + 6, zx - L, 18), Qt.AlignCenter, t.get("zones", ["", ""])[0])
        p.setPen(QColor(147, 197, 253, 190))
        p.drawText(QRectF(zx, Tp + 6, W - R - zx, 18), Qt.AlignCenter, t.get("zones", ["", ""])[1])

        # grid + tick labels
        p.setFont(self._font(9))
        for v in range(30, 71, 10):
            pen = QPen(QColor(120, 100, 200, 55), 1)
            pen.setStyle(Qt.DashLine)
            p.setPen(pen)
            p.drawLine(QPointF(L, Y(v)), QPointF(W - R, Y(v)))
            p.setPen(QColor(LAV))
            p.drawText(QRectF(0, Y(v) - 9, L - 10, 18), Qt.AlignRight | Qt.AlignVCenter, str(v))
        for v in range(0, 8):
            p.setPen(QColor(LAV))
            p.drawText(QRectF(X(v) - 16, H - Bt + 6, 32, 16), Qt.AlignCenter, str(v))
        p.setPen(QColor(150, 135, 210))
        p.drawText(QRectF(L, H - 24, W - L - R, 18), Qt.AlignCenter, t.get("xl", ""))
        p.save()
        p.translate(14, Tp + area.height() / 2)
        p.rotate(-90)
        p.drawText(QRectF(-80, -10, 160, 20), Qt.AlignCenter, t.get("yl", ""))
        p.restore()

        # area + curve
        pts = [QPointF(X(XMIN + (XMAX - XMIN) * i / 140), Y(f(XMIN + (XMAX - XMIN) * i / 140))) for i in range(141)]
        curve = QPainterPath(pts[0])
        for pt in pts[1:]:
            curve.lineTo(pt)
        fill = QPainterPath(QPointF(X(XMIN), Y(self.Y0)))
        for pt in pts:
            fill.lineTo(pt)
        fill.lineTo(QPointF(X(XMAX), Y(self.Y0)))
        fill.closeSubpath()
        g = QLinearGradient(0, Tp, 0, H - Bt)
        g.setColorAt(0, QColor(168, 85, 247, 120))
        g.setColorAt(1, QColor(168, 85, 247, 0))
        p.fillPath(fill, QBrush(g))
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(QColor(168, 85, 247, 55), 9, Qt.SolidLine, Qt.RoundCap))
        p.drawPath(curve)
        p.setPen(QPen(QColor(ORCHID), 3, Qt.SolidLine, Qt.RoundCap))
        p.drawPath(curve)

        # peak marker
        px_, py_ = X(XS), Y(YS)
        dia = QPolygonF([QPointF(px_, py_ - 9), QPointF(px_ + 9, py_), QPointF(px_, py_ + 9), QPointF(px_ - 9, py_)])
        p.setPen(QPen(QColor(VOID), 2))
        p.setBrush(QColor(GOLD))
        p.drawPolygon(dia)
        near = self.px is not None and abs(self.px - XS) < 1.4
        self._pill(p, t.get("pill_peak", "").format(x=f"{XS:g}", y=f"{YS:g}"), px_, py_ - 28,
                   GOLD, QColor(255, 209, 102, 38))

        # chosen point
        if self.px is None:
            self._pill(p, t.get("hint_chart", ""), L + area.width() / 2, H - Bt - 34, LAV, QColor(30, 22, 70, 235), 10)
        else:
            xs = self.px
            y, d = f(xs), df(xs)
            a, b = max(XMIN, xs - 1), min(XMAX, xs + 1)
            pen = QPen(QColor(LAV), 1.8)
            pen.setStyle(Qt.DashLine)
            p.setPen(pen)
            p.drawLine(QPointF(X(a), Y(y + d * (a - xs))), QPointF(X(b), Y(y + d * (b - xs))))
            pen = QPen(QColor(255, 255, 255, 90), 1)
            pen.setStyle(Qt.DotLine)
            p.setPen(pen)
            p.drawLine(QPointF(X(xs), Y(y)), QPointF(X(xs), H - Bt))
            p.setBrush(QColor(GHOST))
            p.setPen(QPen(QColor(ORCHID), 3))
            p.drawEllipse(QPointF(X(xs), Y(y)), 7, 7)
            self._pill(p, t.get("pill_sel", "").format(x=fmt(xs), y=f"{y:.1f}"), X(xs),
                       Y(y) + (32 if near else -30), GHOST, QColor(124, 58, 237, 215))

        # hover tooltip
        if self.hover:
            pos, hx = self.hover
            hy, hd = f(hx), df(hx)
            p.setPen(QPen(QColor(255, 255, 255, 60), 1))
            p.drawLine(QPointF(pos.x(), Tp), QPointF(pos.x(), H - Bt))
            p.setBrush(QColor(ORCHID))
            p.setPen(QPen(QColor(GHOST), 2))
            p.drawEllipse(QPointF(pos.x(), Y(hy)), 5, 5)
            lines = [t["tip"][0].format(x=f"{hx:.1f}"), t["tip"][1].format(y=f"{hy:.1f}"), t["tip"][2].format(d=sgn(hd))]
            fnt = self._font(9, QFont.Bold)
            p.setFont(fnt)
            fm = QFontMetrics(fnt)
            bw = max(fm.horizontalAdvance(s) for s in lines) + 24
            bh = fm.height() * 3 + 18
            bx = pos.x() + 16 if pos.x() + 16 + bw < W - 4 else pos.x() - 16 - bw
            by = max(Tp + 30, min(pos.y() - bh / 2, H - Bt - bh))
            p.setBrush(QColor(14, 10, 34, 240))
            p.setPen(QPen(QColor(168, 85, 247, 150), 1))
            p.drawRoundedRect(QRectF(bx, by, bw, bh), 10, 10)
            p.setPen(QColor(GHOST))
            for i, s in enumerate(lines):
                p.drawText(QRectF(bx + 12, by + 9 + i * fm.height(), bw - 24, fm.height()), Qt.AlignLeft | Qt.AlignVCenter, s)


# ---------- Small widgets ----------
class Card(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName("card")
        self.lay = QVBoxLayout(self)
        self.lay.setContentsMargins(20, 16, 20, 18)
        self.lay.setSpacing(10)


class Kpi(QFrame):
    def __init__(self, accent):
        super().__init__()
        self.setObjectName("kpi")
        self.setStyleSheet(f"QFrame#kpi {{ border-left: 4px solid {accent}; }}")
        lay = QVBoxLayout(self)
        lay.setContentsMargins(20, 14, 16, 14)
        lay.setSpacing(2)
        self.lbl, self.val, self.sub = QLabel(), QLabel("—"), QLabel()
        self.lbl.setObjectName("kpiLbl")
        self.val.setObjectName("kpiVal")
        self.sub.setObjectName("kpiSub")
        for w in (self.lbl, self.val, self.sub):
            lay.addWidget(w)
        self.cur, self.fmt = 0.0, (lambda v: f"{v:.1f}")
        self.anim = QVariantAnimation(self)
        self.anim.setDuration(600)
        self.anim.setEasingCurve(QEasingCurve.OutCubic)
        self.anim.valueChanged.connect(self._tick)

    def _tick(self, v):
        self.cur = float(v)
        self.val.setText(self.fmt(self.cur))

    def show_value(self, end, fmt_fn, animate):
        self.fmt = fmt_fn
        self.anim.stop()
        if animate:
            self.anim.setStartValue(self.cur)
            self.anim.setEndValue(float(end))
            self.anim.start()
        else:
            self.cur = float(end)
            self.val.setText(fmt_fn(self.cur))


def qss(lang):
    fam = "Montserrat" if lang == "en" else "Tajawal"
    return f"""
QWidget {{ background: transparent; color: {GHOST}; font-family: '{fam}','Segoe UI'; font-size: 13px; font-weight: 500; }}
QWidget#root {{ background: qlineargradient(x1:0,y1:0,x2:0.6,y2:1, stop:0 #1d0f4a, stop:0.45 #0b0920, stop:1 {VOID}); }}
QDialog {{ background: #0d0a22; }}
QFrame#card, QFrame#kpi, QFrame#banner {{ background: rgba(23,18,50,215); border: 1px solid rgba(168,85,247,60); border-radius: 16px; }}
QLabel#cardTitle {{ font-size: 13px; font-weight: 700; color: {LAV}; }}
QLabel#h1 {{ font-size: 28px; font-weight: 800; }}
QLabel#dlgTitle {{ font-size: 20px; font-weight: 800; }}
QLabel#brandName {{ font-family: 'Montserrat'; font-size: 22px; font-weight: 800; letter-spacing: 3px; color: #F3EEFF; }}
QLabel#brandSub {{ font-family: 'Montserrat'; font-size: 9px; font-weight: 700; letter-spacing: 6px; color: {ORCHID}; }}
QLabel#chip {{ background: rgba(124,58,237,45); border: 1px solid rgba(168,85,247,90); border-radius: 12px; padding: 3px 12px; color: {LAV}; font-size: 12px; font-weight: 700; }}
QLabel#muted {{ color: #9a8fc9; font-size: 12px; }}
QLabel#kpiLbl {{ color: {LAV}; font-size: 12px; font-weight: 700; }}
QLabel#kpiVal {{ font-family: 'Montserrat'; font-size: 32px; font-weight: 800; }}
QLabel#kpiSub {{ color: {ORCHID}; font-size: 12px; }}
QLabel#formula {{ font-family: 'Cambria','Georgia',serif; font-style: italic; font-size: 21px; }}
QLabel#msg {{ font-size: 15px; font-weight: 700; }}
QLabel#legend {{ font-size: 11px; color: {LAV}; }}
QPushButton#primary {{ background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {VIOLET}, stop:1 {ORCHID}); color: white; border: 0; border-radius: 12px; padding: 13px; font-size: 15px; font-weight: 800; }}
QPushButton#primary:hover {{ background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 #8b4df0, stop:1 #b66bf8); }}
QPushButton#primary:pressed {{ background: {VIOLET}; }}
QPushButton#ghost {{ background: rgba(124,58,237,35); border: 1px solid rgba(168,85,247,100); border-radius: 10px; padding: 8px 18px; font-weight: 700; }}
QPushButton#ghost:hover {{ background: rgba(124,58,237,90); }}
QPushButton#chipBtn {{ background: rgba(124,58,237,30); border: 1px solid rgba(168,85,247,70); border-radius: 14px; padding: 5px 0; min-width: 46px; color: {LAV}; font-weight: 700; }}
QPushButton#chipBtn:hover {{ background: rgba(124,58,237,95); color: white; }}
QFrame#segWrap {{ background: rgba(23,18,50,215); border: 1px solid rgba(168,85,247,70); border-radius: 17px; }}
QPushButton#seg {{ background: transparent; border: 0; border-radius: 14px; padding: 6px 18px; color: {LAV}; font-weight: 800; }}
QPushButton#seg:checked {{ background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {VIOLET}, stop:1 {ORCHID}); color: white; }}
QSlider::groove:horizontal {{ height: 6px; background: #2a1f55; border-radius: 3px; }}
QSlider::sub-page:horizontal {{ background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {VIOLET}, stop:1 {ORCHID}); border-radius: 3px; }}
QSlider::handle:horizontal {{ width: 22px; height: 22px; margin: -8px 0; border-radius: 11px; background: {GHOST}; border: 3px solid {ORCHID}; }}
QTextBrowser {{ background: transparent; border: 0; font-size: 14px; }}
QTableWidget {{ background: transparent; border: 0; gridline-color: #2a1f55; font-size: 14px; }}
QScrollBar:vertical {{ background: transparent; width: 10px; margin: 2px; }}
QScrollBar::handle:vertical {{ background: rgba(168,85,247,120); border-radius: 4px; min-height: 30px; }}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{ background: transparent; }}
QHeaderView::section {{ background: #1a1340; color: {LAV}; border: 0; padding: 9px; font-weight: 700; }}
"""


class Win(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("root")
        self.setWindowTitle("Study-Time Analyzer | Infinity Calculus Team")
        self.setMinimumSize(1080, 760)
        self.resize(1200, 820)
        self.lang, self.calc_x = "en", None

        root = QVBoxLayout(self)
        root.setContentsMargins(30, 18, 30, 16)
        root.setSpacing(14)

        # top bar: brand + language switch
        bar = QHBoxLayout()
        brand = QWidget()
        brand.setLayoutDirection(Qt.LeftToRight)
        bl = QHBoxLayout(brand)
        bl.setContentsMargins(0, 0, 0, 0)
        bl.setSpacing(12)
        bl.addWidget(Logo())
        bn = QVBoxLayout()
        bn.setSpacing(0)
        for txt, obj in (("INFINITY", "brandName"), ("CALCULUS TEAM", "brandSub")):
            lb = QLabel(txt)
            lb.setObjectName(obj)
            bn.addWidget(lb)
        bl.addLayout(bn)
        seg = QFrame()
        seg.setObjectName("segWrap")
        seg.setLayoutDirection(Qt.LeftToRight)
        sl = QHBoxLayout(seg)
        sl.setContentsMargins(4, 4, 4, 4)
        sl.setSpacing(0)
        self.seg_en, self.seg_ar = QPushButton("EN"), QPushButton("ع")
        grp = QButtonGroup(self)
        for b_ in (self.seg_en, self.seg_ar):
            b_.setObjectName("seg")
            b_.setCheckable(True)
            b_.setCursor(Qt.PointingHandCursor)
            grp.addButton(b_)
            sl.addWidget(b_)
        self.seg_en.setChecked(True)
        self.seg_en.clicked.connect(lambda: self.set_lang("en"))
        self.seg_ar.clicked.connect(lambda: self.set_lang("ar"))
        bar.addWidget(brand)
        bar.addStretch()
        bar.addWidget(seg)
        root.addLayout(bar)

        # hero: title, tags, team
        self.title = QLabel()
        self.title.setObjectName("h1")
        self.title.setWordWrap(True)
        tags = QHBoxLayout()
        self.tags = [QLabel() for _ in range(3)]
        for tg in self.tags:
            tg.setObjectName("chip")
            tags.addWidget(tg)
        self.team = QLabel()
        self.team.setObjectName("muted")
        tags.addSpacing(8)
        tags.addWidget(self.team)
        tags.addStretch()
        root.addWidget(self.title)
        root.addLayout(tags)

        # body
        body = QHBoxLayout()
        body.setSpacing(18)
        leftw = QWidget()
        leftw.setFixedWidth(372)
        left = QVBoxLayout(leftw)
        left.setContentsMargins(0, 0, 0, 0)
        left.setSpacing(14)

        c_in = Card()
        self.in_title = QLabel()
        self.in_title.setObjectName("cardTitle")
        self.xv = QLabel()
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 70)
        self.slider.setValue(20)
        self.slider.setLayoutDirection(Qt.LeftToRight)
        self.slider.setCursor(Qt.PointingHandCursor)
        self.slider.valueChanged.connect(self.update_xv)
        lohi_w = QWidget()
        lohi_w.setLayoutDirection(Qt.LeftToRight)
        lohi = QHBoxLayout(lohi_w)
        lohi.setContentsMargins(0, 0, 0, 0)
        self.lo, self.hi = QLabel(), QLabel()
        for lb in (self.lo, self.hi):
            lb.setObjectName("muted")
        lohi.addWidget(self.lo)
        lohi.addStretch()
        lohi.addWidget(self.hi)
        self.quick = QLabel()
        self.quick.setObjectName("muted")
        chips_w = QWidget()
        chips_w.setLayoutDirection(Qt.LeftToRight)
        chips = QHBoxLayout(chips_w)
        chips.setContentsMargins(0, 0, 0, 0)
        chips.setSpacing(6)
        for v in (0, 2, 4, 6, 7):
            cb = QPushButton(str(v))
            cb.setObjectName("chipBtn")
            cb.setCursor(Qt.PointingHandCursor)
            cb.clicked.connect(lambda _=False, v=v: self.slider.setValue(v * 10))
            chips.addWidget(cb)
        chips.addStretch()
        self.btn_calc = QPushButton()
        self.btn_calc.setObjectName("primary")
        self.btn_calc.setCursor(Qt.PointingHandCursor)
        self.btn_calc.clicked.connect(self.calculate)
        for w in (self.in_title, self.xv, self.slider):
            c_in.lay.addWidget(w)
        c_in.lay.addWidget(lohi_w)
        c_in.lay.addSpacing(4)
        c_in.lay.addWidget(self.quick)
        c_in.lay.addWidget(chips_w)
        c_in.lay.addSpacing(6)
        c_in.lay.addWidget(self.btn_calc)

        c_mod = Card()
        self.model_title = QLabel()
        self.model_title.setObjectName("cardTitle")
        c_mod.lay.addWidget(self.model_title)
        for txt in ("y(x) = −2x² + 16x + 35", "y′(x) = −4x + 16"):
            fl = QLabel(txt)
            fl.setObjectName("formula")
            fl.setLayoutDirection(Qt.LeftToRight)
            fl.setAlignment(Qt.AlignLeft)
            c_mod.lay.addWidget(fl)
        self.note = QLabel()
        self.note.setObjectName("muted")
        self.note.setWordWrap(True)
        c_mod.lay.addWidget(self.note)
        left.addWidget(c_in)
        left.addWidget(c_mod)
        left.addStretch()

        right = QVBoxLayout()
        right.setSpacing(14)
        kp = QHBoxLayout()
        kp.setSpacing(14)
        self.k = [Kpi(ORCHID), Kpi(SKY), Kpi(GOLD)]
        for kk in self.k:
            kp.addWidget(kk)
        c_ch = Card()
        top = QHBoxLayout()
        self.ch_title = QLabel()
        self.ch_title.setObjectName("cardTitle")
        self.legend = QLabel()
        self.legend.setObjectName("legend")
        self.legend.setLayoutDirection(Qt.LeftToRight)
        top.addWidget(self.ch_title)
        top.addStretch()
        top.addWidget(self.legend)
        self.plot = Plot()
        c_ch.lay.addLayout(top)
        c_ch.lay.addWidget(self.plot, 1)
        self.banner = QFrame()
        self.banner.setObjectName("banner")
        bnl = QHBoxLayout(self.banner)
        bnl.setContentsMargins(18, 12, 18, 12)
        bnl.setSpacing(14)
        self.chip_st = QLabel()
        self.chip_st.setAlignment(Qt.AlignCenter)
        self.msg = QLabel()
        self.msg.setObjectName("msg")
        self.msg.setWordWrap(True)
        self.banner.setMinimumHeight(66)
        bnl.addWidget(self.chip_st)
        bnl.addWidget(self.msg, 1)
        right.addLayout(kp)
        right.addWidget(c_ch, 1)
        right.addWidget(self.banner)
        body.addWidget(leftw)
        body.addLayout(right, 1)
        root.addLayout(body, 1)

        # footer
        foot = QHBoxLayout()
        self.disc = QLabel()
        self.disc.setObjectName("muted")
        self.disc.setWordWrap(True)
        self.b_steps, self.b_data = QPushButton(), QPushButton()
        for bt in (self.b_steps, self.b_data):
            bt.setObjectName("ghost")
            bt.setCursor(Qt.PointingHandCursor)
        self.b_steps.clicked.connect(lambda: self.steps_dialog().exec())
        self.b_data.clicked.connect(lambda: self.data_dialog().exec())
        foot.addWidget(self.disc, 1)
        foot.addWidget(self.b_steps)
        foot.addWidget(self.b_data)
        root.addLayout(foot)

        self.retranslate(animate=False)
        self.splash = Splash(self)
        self.splash.setGeometry(self.rect())
        self.splash.raise_()

    # ----- behaviour -----
    def resizeEvent(self, e):
        super().resizeEvent(e)
        sp = getattr(self, "splash", None)
        if sp is not None:
            sp.setGeometry(self.rect())

    def update_xv(self, v=None):
        v = self.slider.value() / 10
        t = T[self.lang]
        self.xv.setText(f"<span style='font-family:Montserrat;font-size:46px;font-weight:800'>{v:.1f}</span>"
                        f"<span style='font-size:16px;color:{LAV}'> {t['unit']}</span>")

    def set_lang(self, lang):
        if lang != self.lang:
            self.lang = lang
            self.retranslate(animate=False)

    def calculate(self):
        self.calc_x = self.slider.value() / 10
        self.refresh(animate=True)

    def retranslate(self, animate=False):
        t = T[self.lang]
        rtl = self.lang == "ar"
        self.setStyleSheet(qss(self.lang))
        self.setLayoutDirection(Qt.RightToLeft if rtl else Qt.LeftToRight)
        self.title.setText(t["title"])
        for tg, s in zip(self.tags, t["tags"]):
            tg.setText(s)
        self.team.setText(CREDIT)
        self.in_title.setText(t["in_title"])
        self.lo.setText(t["lo"])
        self.hi.setText(t["hi"])
        self.quick.setText(t["quick"])
        self.btn_calc.setText(t["calc"])
        self.model_title.setText(t["model_title"])
        self.note.setText(t["note"])
        self.ch_title.setText(t["chart_title"])
        lg = t["leg"]
        self.legend.setText(f"<span style='color:{ORCHID}'>●</span> {lg[0]} &nbsp; <span style='color:{LAV}'>●</span> {lg[1]}"
                            f" &nbsp; <span style='color:#fff'>●</span> {lg[2]} &nbsp; <span style='color:{GOLD}'>●</span> {lg[3]}")
        self.disc.setText("ⓘ  " + t["disc"])
        self.b_steps.setText(t["steps_btn"])
        self.b_data.setText(t["data_btn"])
        self.plot.t, self.plot.fam = t, ("Montserrat" if not rtl else "Tajawal")
        self.update_xv()
        self.refresh(animate)
        self.ensurePolished()
        for w in self.findChildren(QWidget):          # sizes depend on the new font: recompute them
            w.ensurePolished()
            w.updateGeometry()
        self.layout().invalidate()
        self.layout().activate()
        QTimer.singleShot(0, lambda: (self.layout().invalidate(), self.layout().activate()))

    def refresh(self, animate):
        t = T[self.lang]
        for kk, key in zip(self.k, ("c1", "c2", "c3")):
            kk.lbl.setText(t[key])
        self.k[0].sub.setText(t["c1s"])
        self.k[1].sub.setText(t["c2s"])
        self.k[2].sub.setText(t["c3s"].format(y=f"{YS:g}"))
        self.k[2].show_value(XS, lambda v: f"{v:g} <span style='font-size:15px'>{t['hrs']}</span>", False)
        if self.calc_x is None:
            self.k[0].val.setText("—")
            self.k[1].val.setText("—")
            self.chip_st.hide()
            self.msg.setText(t["banner_hint"])
            self.plot.update()
            return
        x = self.calc_x
        y, d = f(x), df(x)
        self.k[0].show_value(y, lambda v: f"{v:.1f}<span style='font-size:15px;color:{LAV}'> /100</span>", animate)
        self.k[1].show_value(d, lambda v: sgn(v), animate)
        key = "peak" if abs(d) < 0.25 else "up" if d > 0 else "down"
        color = {"peak": GOLD, "up": ORCHID, "down": SKY}[key]
        self.chip_st.setText(t["st_" + key])
        self.chip_st.setStyleSheet(f"background:{color};color:#0b0920;border-radius:13px;padding:5px 16px;font-weight:800;")
        self.chip_st.show()
        self.banner.setStyleSheet(f"QFrame#banner {{ border-left: 4px solid {color}; }}")
        self.msg.setText(t[key].format(x=fmt(x), d=fmt(abs(d)), s=f"{XS:g}"))
        self.plot.set_x(x, animate)

    # ----- dialogs -----
    def _dialog(self, title, height=560):
        t = T[self.lang]
        d = QDialog(self)
        d.setWindowTitle(title)
        d.resize(620, height)
        d.setLayoutDirection(self.layoutDirection())
        lay = QVBoxLayout(d)
        lay.setContentsMargins(24, 20, 24, 18)
        lay.setSpacing(12)
        ttl = QLabel(title)
        ttl.setObjectName("dlgTitle")
        lay.addWidget(ttl)
        close = QPushButton(t["close"])
        close.setObjectName("ghost")
        close.clicked.connect(d.accept)
        return d, lay, close

    def steps_dialog(self):
        t = T[self.lang]
        d, lay, close = self._dialog(t["steps_title"], 620)
        tb = QTextBrowser()
        opt = tb.document().defaultTextOption()
        opt.setTextDirection(Qt.RightToLeft if self.lang == "ar" else Qt.LeftToRight)
        tb.document().setDefaultTextOption(opt)
        tb.document().setDefaultStyleSheet(f"p {{ margin-top: 0; margin-bottom: 12px; }} b {{ color: {LAV}; }}")
        tb.setHtml("".join(t["s"]) if self.lang == "ar" else "".join(P(s) for s in t["s"]))
        lay.addWidget(tb, 1)
        lay.addWidget(close, 0, Qt.AlignRight)
        return d

    def data_dialog(self):
        t = T[self.lang]
        d, lay, close = self._dialog(t["data_title"], 470)
        tbl = QTableWidget(8, 3)
        tbl.setHorizontalHeaderLabels(t["cols"])
        tbl.verticalHeader().hide()
        tbl.setEditTriggers(QAbstractItemView.NoEditTriggers)
        tbl.setSelectionMode(QAbstractItemView.NoSelection)
        tbl.setShowGrid(True)
        tbl.setFocusPolicy(Qt.NoFocus)
        tbl.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        for i in range(8):
            for j, val in enumerate((i, f(i), df(i))):
                it = QTableWidgetItem(str(val).replace("-", "−"))
                it.setTextAlignment(Qt.AlignCenter)
                if i == XS:
                    it.setForeground(QColor(GOLD))
                tbl.setItem(i, j, it)
            tbl.setRowHeight(i, 38)
        lay.addWidget(tbl, 1)
        lay.addWidget(close, 0, Qt.AlignRight)
        return d


if __name__ == "__main__":
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("infinityteam.studytime.analyzer")
    app = QApplication(sys.argv)
    for ttf in glob.glob(res("fonts", "*.ttf")):
        QFontDatabase.addApplicationFont(ttf)
    app.setWindowIcon(make_icon())
    win = Win()
    win.show()
    sys.exit(app.exec())
