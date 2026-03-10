import flet as ft
from backend.functions import read_env
from frontend.tabs.about_tab import AboutTab
from frontend.tabs.dashboard_tab import DashboardTab
from frontend.tabs.settings_tab import SettingsTab
from frontend.tabs.reports_tab import ReportsTab
from frontend.tabs.welcome_tab import WelcomeTab
from utils.constants import *


def main(page: ft.Page):
    # page.theme_mode = ft.ThemeMode.DARK
    page.window.min_height = 960
    page.window.min_width = 1300
    page.title = f"{program_name} {program_name_suffix} (v{program_version})"
    page.window.width = page.window.min_width
    page.window.height = page.window.min_height

    ########################################################
    # read theme from .env file 
    theme_mode =  read_env("theme_mode") 
    if theme_mode in ["dark", "light", "system"]:
        page.theme_mode = theme_mode # set theme mode from .env file # type: ignore

    ########################################################
    
    welcome_tab = WelcomeTab(page)
    dashboard_tab = DashboardTab(page)
    reports_tab = ReportsTab(page)
    settings_tab = SettingsTab(page_ref=page, dashboard_tab=dashboard_tab)
    about_tab = AboutTab(page)

    def on_tab_change(e):
        print("Selected tab:", e.control.selected_index)

    def on_resize(e):
        dashboard_tab.on_change_size(e)
        reports_tab.on_change_size(e)
    
    page.on_resized = on_resize

    tabs = ft.Tabs(
        selected_index=1,
        animation_duration=300,
        tabs=[
            ft.Tab(
                text=welcome_tab.tab_name,
                icon=welcome_tab.tab_icon,
                content=welcome_tab
            ),
            ft.Tab(
                text=dashboard_tab.tab_name,
                icon=dashboard_tab.tab_icon,
                content=dashboard_tab
            ),
            ft.Tab(
                text=reports_tab.tab_name,
                icon=reports_tab.tab_icon,
                content=reports_tab
            ),
            ft.Tab(
                text=settings_tab.tab_name,
                icon=settings_tab.tab_icon,
                content=settings_tab
            ),
            ft.Tab(
                text=about_tab.tab_name,
                icon=about_tab.tab_icon,
                content=about_tab
            )
        ],
        expand=1,
        on_change=on_tab_change
    )

    page.add(tabs)
