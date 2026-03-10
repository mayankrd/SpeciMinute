import flet as ft
from backend.functions import read_env, write_env
from frontend.tabs.dashboard_tab import DashboardTab

class SettingsTab(ft.Container):
    def __init__(self, page_ref , dashboard_tab: DashboardTab):
        self.tab_name = "Settings"
        self.tab_icon = ft.icons.SETTINGS
        self.dashboard_tab = dashboard_tab
        self.page_ref = page_ref
        # Organize all fields in a logical, centered layout
        super().__init__()
        self.render()

    def on_change_theme_mode(self, e):
        self.page_ref.theme_mode = e.control.value
        # update env
        write_env("theme_mode", str(e.control.value).lower())
        self.page_ref.update()
    
    def update_row_col(self, e):
        print("update row col")
        
        def confirm_update(e):
            print("update row col confirmed")
            write_env("row_count", str(self.row_count_dd.value))
            write_env("column_count", str(self.column_count_dd.value))
            self.dashboard_tab.re_render_page()
            self.page_ref.update()
            
            handle_close(e)
            
        def handle_close(e):
            print("update row col closed") 
            self.page_ref.close(confirm_dlg)
        # confirm update 
        confirm_dlg = ft.AlertDialog(
            modal=True,
            title=ft.Text("Confirm"),
            content=ft.Column([ft.Text("Are you sure to update grid size?", size=16), ft.Text("This will reset all data.", size=17, weight=ft.FontWeight.BOLD)], alignment=ft.MainAxisAlignment.CENTER, height=100, width=300),
            actions=[
                ft.TextButton("Cancel", on_click=handle_close),
                ft.TextButton("Update" , style=ft.ButtonStyle(color=ft.colors.RED, text_style=ft.TextStyle(weight=ft.FontWeight.BOLD)), on_click=confirm_update),
            ],
        )
        
        self.page_ref.open(confirm_dlg)
        self.page_ref.update()
        

    def render(self):
        
        theme_mode_dd = ft.Dropdown(label="Mode", width=120, value = str(read_env("theme_mode")).title(),
                                   on_change=self.on_change_theme_mode,
                                   options=[ft.dropdown.Option("Light"), ft.dropdown.Option("Dark"), ft.dropdown.Option("System")])
        
        self.row_count_dd = ft.Dropdown(label="Row", width=135, value = read_env("row_count"),
                                   options= [ft.dropdown.Option(f"{i}") for i in range(1, 13)])

        self.column_count_dd = ft.Dropdown(label="Column", width=135, value= read_env("column_count"),  
                                   options= [ft.dropdown.Option(f"{i}") for i in range(1, 13)])
        
        update_row_col_btn = ft.FloatingActionButton("Update", width=80, height=40, on_click=self.update_row_col)
        
        self.content = ft.Container(
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                controls=[
                    ft.Row(controls=[ft.Text("Theme: ",  size=18), theme_mode_dd,],
                           alignment=ft.MainAxisAlignment.CENTER),
                    
                    ft.Container(height=10),
                    ft.Row(controls=[ft.Text("Grid Size: ",  size=18), self.row_count_dd,ft.Text("x"), self.column_count_dd, update_row_col_btn,],
                           alignment=ft.MainAxisAlignment.CENTER),
                ],
                alignment=ft.MainAxisAlignment.CENTER,  # Center vertically
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,  # Center horizontally
                expand=True,
            ),
            alignment=ft.alignment.center,  # Center the entire container
            padding=20,
        
        )
    
    
    def re_render_page(self, e= None):
        self.render()
        self.update()