"""Minimal UI theme for Tkinter / ttk (Windows 10 and 11). Same tokens as tokens.css (dark).

usage:
    import tkinter as tk
    from tk_theme import enable_dpi, apply_theme, button, dark_titlebar, P
    enable_dpi()                      # call BEFORE tk.Tk()
    root = tk.Tk(); apply_theme(root); dark_titlebar(root)
    button(root, "Scan", cmd, primary=True).pack()

Limits of Tk: no rounded corners, no shadows, no per-cell colors in Treeview (only per row via tags).
Keep one primary button per view, use mono for paths and numbers, never use emoji (write "[x]" / "[ ]").
Status: written from a pattern used in a Windows cleaner tool; not run on Windows inside this package.
"""
import sys

P = dict(
    bg="#0a0a0a", s1="#0f0f0f", s2="#141414", s3="#1c1c1c", border="#262626", hover="#262626",
    t1="#f2f2f2", t2="#a1a1a1", t3="#6b6b6b", positive="#5fcf9b", negative="#e0766b", caution="#d4b062",
)
SANS = ("Segoe UI", 10)
SANS_MED = ("Segoe UI Semibold", 10)
MONO = ("Consolas", 10)
TITLE = ("Segoe UI", 20)


def enable_dpi():
    """Sharp text on high-DPI screens. Must run before the first Tk window."""
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass


def dark_titlebar(root):
    """Dark native title bar on Windows 10 (build 18985+) and Windows 11."""
    if sys.platform != "win32":
        return
    try:
        import ctypes
        root.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(root.winfo_id())
        value = ctypes.c_int(1)
        for attr in (20, 19):  # DWMWA_USE_IMMERSIVE_DARK_MODE (new / old value)
            ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, attr, ctypes.byref(value), ctypes.sizeof(value))
    except Exception:
        pass


def apply_theme(root):
    """Dark ttk theme: Treeview, headings, scrollbar, progressbar, entry. Returns the palette."""
    from tkinter import ttk
    root.configure(bg=P["bg"])
    st = ttk.Style(root)
    st.theme_use("clam")
    st.configure("Treeview", background=P["s2"], fieldbackground=P["s2"], foreground=P["t1"],
                 rowheight=30, borderwidth=0, font=SANS)
    st.configure("Treeview.Heading", background=P["s1"], foreground=P["t2"], relief="flat", borderwidth=0, font=SANS)
    st.map("Treeview", background=[("selected", P["hover"])], foreground=[("selected", P["t1"])])
    st.map("Treeview.Heading", background=[("active", P["s1"])])
    st.layout("Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
    st.configure("Vertical.TScrollbar", background=P["s3"], troughcolor=P["s1"], bordercolor=P["s1"],
                 arrowcolor=P["t3"], lightcolor=P["s3"], darkcolor=P["s3"])
    st.configure("Horizontal.TProgressbar", troughcolor=P["s3"], background=P["t2"], bordercolor=P["s3"],
                 lightcolor=P["t2"], darkcolor=P["t2"])
    st.configure("TEntry", fieldbackground=P["s2"], foreground=P["t1"], bordercolor=P["border"],
                 lightcolor=P["border"], darkcolor=P["border"], insertcolor=P["t1"])
    return P


def button(parent, text, command, primary=False, **kw):
    """Flat button: primary = off-white fill with dark text, default = surface-3 with a 1px border."""
    import tkinter as tk
    return tk.Button(parent, text=text, command=command, relief="flat", bd=0, padx=14, pady=7, cursor="hand2",
                     font=SANS_MED, bg=P["t1"] if primary else P["s3"], fg=P["bg"] if primary else P["t1"],
                     activebackground="#d8d8d8" if primary else P["hover"],
                     activeforeground=P["bg"] if primary else P["t1"],
                     disabledforeground=P["t3"], highlightthickness=1,
                     highlightbackground=P["t1"] if primary else P["border"], **kw)


def label(parent, text, muted=False, mono=False, size=None, **kw):
    import tkinter as tk
    font = MONO if mono else SANS
    if size:
        font = (font[0], size)
    return tk.Label(parent, text=text, bg=kw.pop("bg", P["bg"]), fg=P["t3"] if muted else P["t1"], font=font, **kw)
