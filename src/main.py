import flet as ft
from view import MainScreen 

def main(page: ft.Page):
    counter =  ft.Text("0" ,  size=50 , data=0)
    def increment_click(e: ft.Event[ft.FloatingActionButton])
        counter.data += 1
        counter.value = str(counter.data)
      
    page.floating_action_button = ft.FloatingActionButton(
        icon=ft.icons.ADD, key="increment" , on_click=increment
    )
    page.add(
        ft.Safe(
            Eexpand=True,
            content=ft.Container(
                content=counter,
                alignment=ft.alignment.CENTER,
                ),
            )
    )

if __name__ == "__main__":
   ft __