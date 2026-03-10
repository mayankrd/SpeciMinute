import flet as ft
from frontend.custom_components import *
from utils.constants import * 

class AboutTab(ft.Container):
    def __init__(self, page_ref: ft.Page):
        self.tab_name = "About"
        self.tab_icon = ft.icons.INFO
        self.page_ref = page_ref
        
        dev_icon_l1 = ft.Text(
            disabled=False,
            text_align=ft.TextAlign.CENTER,
            spans=[
                
                ft.TextSpan("Developer:  "),
                ft.TextSpan(
                    "Muneeb Ahmad.",
                    ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE),
                    url=EMAIL_URL,
                    on_click=lambda e: show_snakbar_and_copy(self.page_ref,EMAIL_URL),
                ),
                            ],
        )
        dev_icon_l2 = ft.Text(
            disabled=False,
            text_align=ft.TextAlign.CENTER,
            spans=[
                ft.TextSpan("["),
                
                ft.TextSpan(
                    COMPANY_NAME,
                    ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE, color=ft.colors.ORANGE),
                    url=WEBSITE_URL,
                    on_click=lambda e: show_snakbar_and_copy(self.page_ref,WEBSITE_URL),
                ),
                
                ft.TextSpan(" | "),
                ft.TextSpan(
                    "Fiverr",
                    ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE, color=ft.colors.GREEN),
                    url=FIVERR_URL,
                    on_click=lambda e: show_snakbar_and_copy(self.page_ref,FIVERR_URL),
                ),
                ft.TextSpan(" | "),
                ft.TextSpan(
                    "Github",
                    ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE, color=ft.colors.BLUE_ACCENT),
                    url=GITHUB_URL,
                    on_click=lambda e: show_snakbar_and_copy(self.page_ref,GITHUB_URL),
                ),
                ft.TextSpan("]"),
                
            ],
        )

        
        expansion_tile = ft.ExpansionTile(
            tile_padding=ft.padding.only(left=150, right=150),
            controls_padding=ft.padding.only(left=150, right=150),
            title=ft.Text("About Program", style=ft.TextThemeStyle.TITLE_MEDIUM, text_align=ft.TextAlign.CENTER),
            affinity=ft.TileAffinity.TRAILING,
            maintain_state=True,
            
            controls=[ft.Text(f"{PROGRAM_DETAILS}" , size=16)],)

        super().__init__()
        self.content = ft.Column(
            controls=[
               
                expansion_tile,
                
                ft.Text(f"Version : {program_version}"),
                ft.Divider(leading_indent = 90, trailing_indent = 90),
                
                
                ft.Text(f"By {CLIENT_COMPANY_NAME}", style=ft.TextThemeStyle.TITLE_LARGE),
                ft.Text(f"All rights reserved."),
            # ft.Container(height=20),
            ft.Divider(leading_indent = 90, trailing_indent = 90),
                
            ft.Row(controls=[dev_icon_l1,
            dev_icon_l2], alignment=ft.MainAxisAlignment.CENTER),
            
            
            ft.Container(height=20),
             
            ],
            scroll=ft.ScrollMode.AUTO,
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
        
        self.alignment = ft.alignment.center