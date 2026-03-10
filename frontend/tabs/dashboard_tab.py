import asyncio
import time
import flet as ft
import random
from backend.functions import read_env, write_env
from frontend.custom_components import MSG_TYPE, show_snack_bar
from frontend.widgets.timer_btn import TimerBtn, load_timers_details, save_timer_buttons



class DashboardTab(ft.Container):
    def __init__(self, page_ref):
        self.tab_name = "Dashboard"
        self.tab_icon = ft.icons.DASHBOARD
        self.page_ref = page_ref
        self.row_btns = {}#[]
        # Organize all fields in a logical, centered layout
        super().__init__()
        self.render()
        


    def on_btn_click(self, key: str):
        # if not running 
        print(key)
        # if not self.row_btns[key].running:
        #     self.row_btns[key].clicked()
        # else:
        self.row_btns[key].clicked()
        self.update_sorted_time_list()
        save_timer_buttons(self.row_btns)  # Save state after clicking
        # print(f"Button {key} clicked")
        # self.row_btns[key].clicked()
        # # time.sleep(0.1)
        # self.update_sorted_time_list()
        
    def all_buttons_which_are_on (self):
        output = []

        for btn in list(self.row_btns.values()):
            # print(btn)
            if btn.running: # type: ignore
                res = btn.get_btn_details() # type: ignore
                if res[1] : 
                    output.append(res)
                
        # sort bases on btn[1]
        output.sort(key=lambda x: x[1] , reverse=True)
        # print(output)
        return output

    def animate_btn(self, key):
        print(key)
        self.row_btns[key].custom_animate()

    def update_sorted_time_list(self):
        self.sorted_time_list_ui.controls.clear()
        
        all_times = self.all_buttons_which_are_on()
        if all_times:
            for i , data in enumerate(all_times):
                name = data[0]
                float_time = data[1]
                note = data[2]
                time_passed = abs(float_time)
                over_time = False
                if time_passed > 60 * 60:
                    over_time = True
                hours, remainder = divmod(int(time_passed), 3600)
                minutes, seconds = divmod(remainder, 60)
                actual_time = f"{hours}:{minutes:02}:{seconds:02}" # type: ignore
                self.sorted_time_list_ui.controls.append(ft.FloatingActionButton(content=ft.Row(
                    controls=[ft.Text(f"{i+1}. {name}" , color = None if not over_time else "red", size=15),
                              ft.VerticalDivider(width=2),
                              ft.Text(f"{note}", width=100 ),
                              ft.VerticalDivider(width=2),
                              ft.Text(f"{actual_time}" , color = None if not over_time else "red", size=16, width=55)
                              ],
                    expand=True, 
                    alignment= ft.MainAxisAlignment.SPACE_EVENLY, 
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                    
                    ), width=350, 
                    on_click = lambda e, btn_name = f"{name}": self.animate_btn(btn_name)))
        else:
            self.sorted_time_list_ui.controls.append(ft.Text(value=f"No timer started yet."))
        self.sorted_time_list_ui.update()
    ############################# loop
    async def update_time (self):
        while self.running:
            self.update_sorted_time_list()
            save_timer_buttons(self.row_btns)
            await asyncio.sleep(1)
            
    def did_unmount(self):
        self.running = False
    
    def did_mount(self):
        self.running = True
        self.page_ref.run_task(self.update_time)
    ##################################
        

    def render(self):
        
        buttons_grid = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            controls=[
                
            ],
            alignment=ft.MainAxisAlignment.CENTER,  # Center vertically
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,  # Center horizontally
        )
    
        row_count = read_env("row_count")
        column_count = read_env("column_count")
        if row_count == None: 
            row_count = 12
            # write to env file
            write_env("row_count", "12")
        if column_count == None:
            column_count = 12
            # write to env file
            write_env("column_count", "12")
            
        self.row_count = int(row_count)
        self.column_count = int(column_count)

        # for i in range(self.row_count*self.column_count):
        #     row_n = i // self.column_count
        #     col_n = i % self.column_count
        #     # self.row_btns.append(TimerBtn( page=self.page_ref,   btn_text=f"R{row_n +1} | C{col_n +1}" , 
        #     #                                on_click = lambda e, btn_num = i : self.on_btn_click(btn_num=btn_num)))
        #     self.row_btns[f"R{row_n +1} | C{col_n +1}"] = TimerBtn( page=self.page_ref,   btn_text=f"R{row_n +1} | C{col_n +1}" , 
        #                                    on_click = lambda e, btn_name = f"R{row_n +1} | C{col_n +1}" : self.on_btn_click(key=btn_name))
        
        # Load previously saved buttons (if available)
        
        saved_buttons = load_timers_details()

        for i in range(self.row_count * self.column_count):
            row_n = i // self.column_count
            col_n = i % self.column_count
            btn_name = f"R{row_n +1} | C{col_n +1}"

            if btn_name in saved_buttons:
                # self.row_btns[btn_name] = saved_buttons[btn_name]  # type: ignore
                # self.row_btns[btn_name].update_on_click(lambda e, key=btn_name: self.on_btn_click(key=key))
                btn = TimerBtn(page=self.page_ref, btn_text= saved_buttons[btn_name]["base_name"] , 
                               on_click=lambda e, key=btn_name: self.on_btn_click(key=key), 
                               running = saved_buttons[btn_name]["running"],
                               start_time= saved_buttons[btn_name]["start_time"],
                               note = saved_buttons[btn_name]["note"])
                btn.end_time = saved_buttons[btn_name]["end_time"]
                
                self.row_btns[btn_name] = btn
            else:
                self.row_btns[btn_name] = TimerBtn(
                    page=self.page_ref,
                    btn_text=btn_name,
                    on_click=lambda e, key=btn_name: self.on_btn_click(key=key)
                )
            
        
        count = 0 
        for _ in range(self.row_count):
            temp_row = []
            for _ in range( self.column_count):
                temp_row.append(list(self.row_btns.values())[count])
                count += 1
                
            buttons_grid.controls.append(ft.Row(controls=temp_row))
        
        self.main_area = ft.Container(
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                controls=[
                   buttons_grid 
                ],
                alignment=ft.MainAxisAlignment.START,  # Center vertically
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,  # Center horizontally
                expand=True,
            ),
            alignment=ft.alignment.center,  # Center the entire container
            # padding=20,
            height=self.page_ref.window.min_height -175, 
            expand=3
        )

        self.sorted_time_list_ui = ft.Column(controls=[
                  ft.Text(value=f"No timer started yet.")
                ],
                alignment=ft.MainAxisAlignment.CENTER,  # Center vertically
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,  # Center horizontally
                expand=True,
            )

        side_panel_content  =ft.Column(
                scroll=ft.ScrollMode.AUTO,
                controls=[
                  ft.Text("Sorted List", size=20, weight=ft.FontWeight.BOLD)  ,
                  self.sorted_time_list_ui
                ],
                alignment=ft.MainAxisAlignment.START,  # Center vertically
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,  # Center horizontally
                expand=True,
            )
    
       
        self.side_panel = ft.Container(
            # bgcolor=ft.colors.PRIMARY_CONTAINER,
            # expand=1, 
            border_radius=ft.border_radius.all(10),
            content=side_panel_content,
            padding=ft.padding.only(left=10, right=0, top=5, bottom=5),
            height=self.page_ref.window.min_height -175, 
            width = 350,
            alignment=ft.alignment.center,  # Center the entire container
        )
        
        self.all_content = ft.Row(controls=[ self.main_area, ft.VerticalDivider(width=2,thickness=2),self.side_panel], expand=1)
       
        

        self.content = ft.Container(
            content=ft.Column(
                # scroll=ft.ScrollMode.AUTO,
                controls=[
                     self.all_content
                ],
                alignment=ft.MainAxisAlignment.CENTER,  # Center vertically
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,  # Center horizontally
                expand=True,
            ),
            
            alignment=ft.alignment.center,  # Center the entire container
            padding=20,
        )
    
    
    def on_change_size(self, e):
        # 
        # print("change size")
        self.side_panel.height = self.page_ref.window.height -175
        self.main_area.height = self.page_ref.window.height -175
        self.side_panel.update()
        self.main_area.update()
        
        # update whole list of buttons font size
        
        for btn in list(self.row_btns.values()):
            btn.update_font_size(self.page_ref.window.width // 130)
        
        # self.page_ref.update()
        
    
    def re_render_page(self, e= None):
        # del all buttons
        self.row_btns.clear()
        self.row_btns = {}
        self.render()
        self.update()