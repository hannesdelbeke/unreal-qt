"""
Dark native title bar for Qt windows on Windows, to match Unreal's UI.
"""
import ctypes
import sys

# window attributes, see DWMWINDOWATTRIBUTE in the Windows docs
_USE_IMMERSIVE_DARK_MODE = 20
_USE_IMMERSIVE_DARK_MODE_OLD = 19  # Windows 10 before version 2004
_CAPTION_COLOR = 35  # Windows 11
_TEXT_COLOR = 36  # Windows 11

UNREAL_GREY = "#151515"
UNREAL_GREY_WHITE = "#c0c0c0"


def _colorref(hex_color):
    """Convert "#rrggbb" to a Windows COLORREF, which is 0x00bbggrr."""
    red, green, blue = bytes.fromhex(hex_color.lstrip("#"))
    return red | green << 8 | blue << 16


def set_dark_title_bar(widget, caption_color=UNREAL_GREY, text_color=UNREAL_GREY_WHITE):
    """
    Make the native title bar of the widget's window dark.

    Call it again after changing window flags, since Qt then recreates the native window.

    Args:
        widget (QWidget): a window, or any widget inside it
        caption_color (str): title bar color as "#rrggbb", only used on Windows 11
        text_color (str): title text color as "#rrggbb", only used on Windows 11

    Returns:
        bool: True if Windows switched the title bar to dark mode, False outside Windows or if unsupported
    """
    if sys.platform != "win32":
        return False

    from ctypes import wintypes

    set_window_attribute = ctypes.WinDLL("dwmapi").DwmSetWindowAttribute
    set_window_attribute.argtypes = [wintypes.HWND, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD]
    set_window_attribute.restype = ctypes.c_long  # HRESULT, 0 on success

    window_handle = int(widget.window().winId())

    def set_attribute(attribute, value):
        data = wintypes.DWORD(value)
        return set_window_attribute(window_handle, attribute, ctypes.byref(data), ctypes.sizeof(data)) == 0

    is_dark = set_attribute(_USE_IMMERSIVE_DARK_MODE, 1) or set_attribute(_USE_IMMERSIVE_DARK_MODE_OLD, 1)
    # these fail without side effects before Windows 11
    set_attribute(_CAPTION_COLOR, _colorref(caption_color))
    set_attribute(_TEXT_COLOR, _colorref(text_color))
    return is_dark
