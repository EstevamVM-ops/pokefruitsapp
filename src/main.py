import flet as ft
import database
from view import create_home_view, create_details_view


def main(page: ft.Page):
    page.title = "PokefruitApp"
    database.create_table()
    selected = {"pokefruit": None}

    def home():
        page.views.clear()
        page.views.append(create_home_view(page, open_details))
        page.update()

    def open_details(pokefruit):
        selected["pokefruit"] = pokefruit
        page.go("/detalhes")

    def route_change(e):
        if page.route == "/detalhes" and selected["pokefruit"] is not None:
            page.views.clear()
            page.views.append(create_home_view(page, open_details))
            page.views.append(create_details_view(page, selected["pokefruit"]))
            page.update()
        else:
            home()

    page.on_route_change = route_change
    page.on_view_pop = lambda e: page.go("/")
    page.go("/")


if __name__ == "__main__":
    ft.run(main)
