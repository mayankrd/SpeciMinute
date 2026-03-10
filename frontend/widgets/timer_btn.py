import asyncio
import time
import flet as ft
import pickle
from database.db_functions import EntryDatabase
from utils.paths import FOLDER_PATH     

def save_timer_buttons(timer_buttons : dict, filename= FOLDER_PATH +"/timer_buttons.pkl"):
    # write basename, start_time, running, note, end time 
    with open(filename, "wb") as f:
        for btn in timer_buttons.values():
            # if button is of type TimerBtn
            if not isinstance(btn, TimerBtn):
                # print("btn is not of type TimerBtn")
                continue
            
            pickle.dump(btn.to_dict(), f)
            

def load_timers_details( filename= FOLDER_PATH +"/timer_buttons.pkl"):
    try:
        with open(filename, "rb") as f:
            timer_buttons = {}
            while True:
                try:
                    data = pickle.load(f)

                    if data["start_time"] is None:
                        continue
                    data = {
                        "base_name": data["base_name"],
                        "start_time": data["start_time"],
                        "running": data["running"],
                        "note": data["note"],
                        "end_time": data["end_time"],
                    }
                    if "overtime" not in data:
                        data["overtime"] = False
                    else: 
                        data["overtime"] = data["overtime"]
                    timer_buttons[data["base_name"]] = data
                except (EOFError, pickle.UnpicklingError):
                    break
            return timer_buttons
    except FileNotFoundError:
        return {}


class TimerBtn(ft.PopupMenuButton):

    def __init__(self,  page: ft.Page, btn_text: str, on_click = None , running = False, start_time = None, note = '', *args, **kwargs):
       
        
        self.running = running
        super().__init__(*args,  **kwargs)
        # take btn text from kwargs
        self.note = note
        self.base_name = btn_text
        self.start_time = start_time
        self.end_time = None
        self.expand = True
        self.page_ref = page
        self.overtime = False  # true if time  is over 60 min or less than 30 min
        self.written_to_db = False
        self.content = ft.FloatingActionButton(
            text="",
            # disabled=True,
            disabled= running,
            on_click=on_click,
            content=ft.Text(self.base_name,
                            #    size=15,
                            weight=ft.FontWeight.W_600,
                            #    expand=True
                            ),
            # mini=True,
            height=40,
        )

        
        if len(self.note)>0:
            self.tooltip = self.base_name + '\n' + self.note
        else:
            self.tooltip = self.base_name
            
        self.scale = ft.transform.Scale(scale=1)
        self.animate_scale = ft.animation.Animation(
            400, ft.AnimationCurve.LINEAR_TO_EASE_OUT)
        self.on_animation_end = self.reset_scale
        self.content.bgcolor = ft.colors.GREY
        self.on_hover = self.custom_animate
        self.height = 50

        self.menu_position = ft.PopupMenuPosition.UNDER

        self.add_note_tf = ft.TextField(
            value=self.note,
            label="Note", width=300, max_lines=1, expand=True, on_change=self.update_note)
        self.update_note_btn = ft.FloatingActionButton(
            icon=ft.icons.EDIT,
            text="Update Note",
            disabled=True,
            # mini=True,
            height=40,
        )
        self.stop_timer_btn = ft.FloatingActionButton(

            icon=ft.icons.STOP_ROUNDED,
            text="Stop Timer",
            disabled=True,
            bgcolor=ft.colors.RED,
            # mini=True,
            height=40,
        )
        self.items = [
            ft.PopupMenuItem(
                disabled=True,
                content=ft.Column(
                    controls=[
                        self.add_note_tf
                    ],
                    width=250,

                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            ),
        
            ft.PopupMenuItem(
                # disabled=True,
                on_click=self.stop_timer,
                content=ft.Column(
                    controls=[
                        self.stop_timer_btn
                    ],
                    width=250,

                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            ),
        ]

    
    def to_dict(self):
        return {
                "base_name": self.base_name,
                "start_time": self.start_time,
                "running": self.running,
                "note": self.get_note(),
                "end_time": self.end_time,
                "overtime": self.overtime
            }    
    
    
    def stop_timer(self, e):

        def handle_confirm(e):
            self.end_time = time.time()
            total_time_taken = float(self.end_time) - float(self.start_time or 0 )    
            MIN = 60 
            if total_time_taken > 60 * MIN or total_time_taken < 30 * MIN:
                self.overtime = True       
                EntryDatabase().create_or_update_entry(self.to_dict())
            self.reset_main()
            self.page_ref.close(conf_dlg)

        # confirm before reset
        conf_dlg = ft.AlertDialog(
            modal=True,
            title=ft.Text("Please confirm"),
            content=ft.Text("Do you really want to end this timer?"),
            actions=[
                ft.TextButton(
                    "No", on_click=lambda e: self.page_ref.close(conf_dlg)),
                ft.TextButton("Yes", style=ft.ButtonStyle(
                    color=ft.colors.RED), on_click=handle_confirm),

            ],
            actions_alignment=ft.MainAxisAlignment.END,

        )

        self.page_ref.open(conf_dlg)
        # self.reset_main()

    def update_note(self, e = None):
        self.note = self.add_note_tf.value
        
        if self.note and len(self.note)>0:
            self.tooltip = self.base_name + '\n' + self.note
        else:
            self.tooltip = self.base_name
            
        self.update()
        
        
    def disable_parent_btn(self):
        self.content.disabled = True  # type: ignore
        self.content.update()  # type: ignore

    def enable_parent_btn(self):
        self.content.disabled = False  # type: ignore
        self.content.update()  # type: ignore

    def update_btn_text(self, text):
        self.content.content.value = text  # type: ignore
        self.update()

    def update_btn_color(self, color):
        if self.content.bgcolor == color: # type: ignore
            return
        self.content.bgcolor = color  # type: ignore
        try:
            self.update()
        except:
            pass

    def update_font_size(self, font_size):
        font_size = max(font_size, 15)
        if font_size != 15:
            self.content.content.weight = ft.FontWeight.W_600  # type: ignore

        self.content.content.size = font_size  # type: ignore
        # print(font_size)
        self.update()

    def set_note(self, note):
        self.note = note
        
        if self.note and len(self.note)>0:
            self.tooltip = self.base_name + '\n' + self.note
        else:
            self.tooltip = self.base_name
        
    def get_note(self):
        return self.note

    def reset_scale(self, e):
        self.scale = 1
        self.update()

    def get_time_value(self):
        if self.content.content.value == self.base_name:  # type: ignore
            return None
        return self.content.content.value  # type: ignore

    def get_btn_details(self):

        if self.start_time == None:
            return (self.base_name, None)
        return (self.base_name, time.time() - self.start_time, self.get_note())

    def custom_animate(self):
        # print("animate")
        self.scale = 1.25
        self.update()

    def update_btn_text_clr(self, color):
        self.content.content.color = color # type: ignore
        self.update()

    async def update_time(self):
        MIN = 60
        while self.running:
            # print(":", self.running)
            try:
                if self.start_time == None:
                    return
                time_elapsed = time.time() - self.start_time

                if time_elapsed > 60 * MIN:
                    self.update_btn_color("grey")  # type: ignore
                    self.overtime = True
                    
                    self.update_btn_text_clr(ft.Colors.RED_700)
                elif time_elapsed > 30 * MIN:
                    self.update_btn_color("green")  # type: ignore
                else:
                    self.update_btn_color("red")

                time_passed = abs(time_elapsed)

                hours, remainder = divmod(int(time_passed), 3600)
                minutes, seconds = divmod(remainder, 60)

                # self.text = f"{hours}:{minutes:02}:{seconds:02}"
                self.update_btn_text(
                    f"{hours}:{minutes:02}:{seconds:02}")  # type: ignore
                self.update()
                
                # write to database if > 60 min
                if self.written_to_db == False and time_elapsed > 60 * MIN:
                    EntryDatabase().create_or_update_entry(self.to_dict())
            
            except Exception as e: 
                print("Timer Btn Loop Error :", e)
                
            await asyncio.sleep(0.5)

    def clicked(self):
        print("clicked", self.running)
        
        if self.running:
            self.reset_main()
        else:
            self.start_time = time.time()
            self.running = True
            self.did_mount()
            self.disable_parent_btn()

    def reset_main(self):
        self.start_time = None
        self.written_to_db = False
        self.running = False
        self.overtime = False
        
        # reset note tf
        self.add_note_tf.value = ''
        self.update_btn_text_clr(None)
        self.set_note("")
        self.enable_parent_btn()
        self.update_btn_color("grey")
        self.update_btn_text(self.base_name)
        self.update()
        self.did_unmount()

    def did_unmount(self):
        self.running = False

    def did_mount(self):
        # self.running = True
        self.page_ref.run_task(self.update_time)

    