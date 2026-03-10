import asyncio
import datetime
import time
import flet as ft

from backend.functions import get_today_y_m_d
from database.db_functions import EntryDatabase
from frontend.widgets.timer_btn import load_timers_details


class ReportsTab(ft.Container):
    def __init__(self, page_ref):
        self.tab_name = "Reports"
        self.tab_icon = ft.icons.RUNNING_WITH_ERRORS_ROUNDED
        self.page_ref = page_ref
        self.running = False
        # Organize all fields in a logical, centered layout
        super().__init__()
        self.render()

    def filter_by_date(self, e):
        selected_date = str(self.date_picker.value).split(" ")[0]
        print("Selected date:", selected_date)
        if selected_date:

            self.date_picker_btn.text = selected_date.split(" ")[
                0]  # type: ignore
            self.date_picker_btn.update()  # type: ignore

        self.refresh_ui()  # type: ignore

    def refresh_ui(self):
        pass

    def render(self):

        today_day = datetime.datetime.now().day
        today_month = datetime.datetime.now().month
        today_year = datetime.datetime.now().year

        self.date_picker = ft.DatePicker(
            first_date=datetime.datetime(year=2025, month=1, day=1),
            current_date=datetime.datetime(
                year=today_year, month=today_month, day=today_day),
            last_date=datetime.datetime(*get_today_y_m_d()),  # today's date
            on_change=self.filter_by_date,
        )
        self.date_picker_btn = ft.FloatingActionButton(
            icon=ft.Icons.CALENDAR_TODAY,
            # text="Select Date",
            text=f"{today_year}-{today_month:02}-{today_day:02}",
            mini=True,
            on_click=lambda e: self.page_ref.open(control=self.date_picker),
        )
        self.settings_panel = ft.Row(
            # height=70,
            controls=[
                self.date_picker_btn,  # self.reset_date_btn
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        )

        self.data_list = ft.Column(
            controls=[ft.Text("No Data Available", size=20)],
            scroll=ft.ScrollMode.AUTO,
            expand=True,
            alignment=ft.MainAxisAlignment.CENTER,

        )
        self.data_list_container = ft.Container(
            content=self.data_list,
            alignment=ft.alignment.top_center,
            height=500
        )
        self.content = ft.Container(
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                controls=[
                    ft.Text("Reports", size=25, weight=ft.FontWeight.W_600),
                    ft.Container(height=5),
                    self.settings_panel,
                    ft.Container(height=10),
                    self.data_list_container
                ],
                alignment=ft.MainAxisAlignment.START,  # Center vertically
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,  # Center horizontally
                expand=True,
            ),
            alignment=ft.alignment.top_center,  # Center the entire container
            padding=20,

        )

    def re_render_page(self, e=None):
        self.render()
        self.update()

    def re_render_data_list(self):
        data_list = []
        self.data_list.controls = []
        selected_date = str(self.date_picker_btn.text).split(" ")[0]
        # print("Selected date:", selected_date)
        # load current buttons
        for btn in load_timers_details().values():
            if btn['overtime'] == True:
                data_list.append(btn)

        # overtimes from current date
        for btn in EntryDatabase().get_entries_by_date(selected_date):
            if btn['overtime'] == True:
                data_list.append(btn)

        if data_list == []:
            self.data_list.controls.append(
                ft.Text("No Data Available", size=20))

        else:

            # drawing on ui
            for i, data in enumerate(data_list):
                # print("-->",data)
                overtime = data['overtime']  # type: ignore

                if not overtime:
                    return True

                name = data['base_name']  # type: ignore
                note = data['note']  # type: ignore
                start_time = data['start_time']  # type: ignore

                end_time = data['end_time']
                # print("end time", end_time)

                if end_time is None:
                    _end_time = time.time()
                else:
                    _end_time = end_time
                time_passed = abs(_end_time - start_time)

                hours, remainder = divmod(int(time_passed), 3600)
                minutes, seconds = divmod(remainder, 60)
                # type: ignore
                actual_time = f"{hours}:{minutes:02}:{seconds:02}"

                #! working below
                self.data_list.controls.append(ft.FloatingActionButton(content=ft.Row(
                    controls=[ft.Text(f"{i+1}. {name}",  size=15),
                              ft.VerticalDivider(width=2),
                              ft.Text(f"{note}", width=100),
                              ft.VerticalDivider(width=2),
                              ft.Text(
                        f"{actual_time}", size=16, width=55, color=None if end_time else "red"),
                    ],

                    expand=True,


                    alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER

                ), width=450,
                    disabled=True,
                    # bgcolor="grey" if end_time else None,
                ))

        self.data_list.update()

    async def update_data_list(self):
        while self.running:
            self.re_render_data_list()
            await asyncio.sleep(0.5)

    def reset_main(self):
        self.running = False
        self.did_unmount()

    def did_unmount(self):
        self.running = False

    def did_mount(self):
        self.running = True
        self.page_ref.run_task(self.update_data_list)

    def on_change_size(self, e):
        #
        # print("change size")
        self.data_list_container.height = self.page_ref.window.height - 320
        self.data_list_container.update()
