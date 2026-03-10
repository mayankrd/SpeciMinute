import flet as ft

from utils.constants import CLIENT_COMPANY_LOGO_PATH


class WelcomeTab(ft.Container):
    def __init__(self, page_ref):
        self.tab_name = "Welcome"
        self.tab_icon = ft.icons.HELP_CENTER_OUTLINED
        self.page_ref = page_ref
        # Organize all fields in a logical, centered layout
        super().__init__()
        self.render()

    def render(self):
        
        welcome_line_txt = ft.Text("Welcome to Speciminute", size=22, weight=ft.FontWeight.BOLD)
        
        how_to_use_txt = ft.Text(size= 19)
        
        how_to_use_txt.value = ("How to use:\n\n"
                            "1. Set grid dimensions to match your rack by adding or deleting rows/columns.\n"
                            "2. Click a square to mark it for a tube. It turns both red and starts a 60-minute timer.\n"
                            "3. At 30 minutes, it turns green, ready to be spun.\n"
                            "4. Click and choose 'Stop Timer' to reset.\n"
                            "5. Use 'Add Note' anytime for further organization.")
        
        
        
        self.content = ft.Container(
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                controls=[
                    ft.Image(
                    src=CLIENT_COMPANY_LOGO_PATH,
                    width=300,
                    height=250,
                    fit=ft.ImageFit.FIT_HEIGHT,
                    border_radius=ft.border_radius.all(10),
                ),
                    
                    welcome_line_txt,
                    ft.Container(height=20), 
                    how_to_use_txt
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