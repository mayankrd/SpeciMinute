import flet as ft

class MSG_TYPE:
    SUCCESS = "success"
    ERROR = "error"
    INFO = "info"
    WARNING = "warning"

def show_snack_bar(page_ref : ft.Page, text : str , type = MSG_TYPE.INFO, duration = 2500):
    if type == MSG_TYPE.SUCCESS:
        text = "✅ " + text
    elif type == MSG_TYPE.ERROR:
        text = "❌ " + text
    elif type == MSG_TYPE.WARNING:
        text = "⚠️ " + text
    else:
        text = "ℹ️ " + text
    
    page_ref.open(ft.SnackBar(ft.Text(text)  , duration=duration))

def show_snakbar_and_copy(page_ref : ft.Page, text : str):
    
    page_ref.open(ft.SnackBar(ft.Text("📋 Copied to Clipboard."), duration=4000))
    page_ref.update()
    # print(text)
    page_ref.set_clipboard(text)
