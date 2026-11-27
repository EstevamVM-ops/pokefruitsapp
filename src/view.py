import asyncio
import cv2
import flet as ft
import flet_camera as fc
import numpy as np
import database
from network import get_pokefruit_by_code


def create_home_view(page, open_details):
    status = ft.Text("Aponte a câmera para o QR Code do Pokefruit.")
    camera = fc.Camera(preview_enabled=True)
    button = ft.Button("Ler", icon=ft.Icons.QR_CODE_SCANNER)
    state = {"running": False, "ready": False}

    async def read_code(e):
        if state["running"]:
            return
        state["running"] = True
        button.disabled = True
        status.value = "Iniciando a câmera..."
        page.update()
        try:
            if not state["ready"]:
                cameras = await camera.get_available_cameras()
                if not cameras:
                    raise RuntimeError("Nenhuma câmera encontrada.")
                selected = next((c for c in cameras if c.lens_direction == fc.CameraLensDirection.BACK), cameras[0])
                await camera.initialize(
                    description=selected,
                    resolution_preset=fc.ResolutionPreset.MEDIUM,
                    enable_audio=False,
                    image_format_group=fc.ImageFormatGroup.JPEG,
                )
                state["ready"] = True

            detector = cv2.QRCodeDetector()
            status.value = "Procurando QR Code..."
            page.update()
            while state["running"]:
                raw = await camera.take_picture()
                image = cv2.imdecode(np.frombuffer(raw, dtype=np.uint8), cv2.IMREAD_COLOR)
                if image is not None:
                    code, _, _ = detector.detectAndDecode(image)
                    if code:
                        status.value = "Código encontrado. Consultando servidor..."
                        page.update()
                        pokefruit = await asyncio.to_thread(get_pokefruit_by_code, code)
                        await asyncio.to_thread(database.save_pokefruit, pokefruit)
                        state["running"] = False
                        open_details(pokefruit)
                        return
                await asyncio.sleep(0.5)
        except Exception as error:
            status.value = f"Erro: {error}"
        finally:
            state["running"] = False
            button.disabled = False
            page.update()

    button.on_click = read_code
    return ft.View(
        route="/",
        appbar=ft.AppBar(title=ft.Text("PokefruitApp")),
        controls=[ft.Column(
            controls=[
                ft.Text("Leitor de Pokefruits", size=24, weight=ft.FontWeight.BOLD),
                ft.Container(content=camera, height=320, expand=True),
                button,
                status,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=16,
        )],
        padding=20,
    )


def create_details_view(page, pokefruit):
    def values(items):
        return ", ".join(items) if items else "Não informado"

    picture = ft.Image(src=pokefruit.url_image, width=200, height=200, fit=ft.ImageFit.CONTAIN) if pokefruit.url_image else ft.Text("Imagem não disponível")
    info = [
        ft.Text(f"Nome: {pokefruit.name}", size=22, weight=ft.FontWeight.BOLD),
        ft.Text(f"Código: {pokefruit.code}"),
        ft.Text(f"Tipo: {values(pokefruit.type)}"),
        ft.Text(f"Peso: {pokefruit.weight_g} g"),
        ft.Text(f"Altura: {pokefruit.height_cm} cm"),
        ft.Text(f"Fraquezas: {values(pokefruit.weakness)}"),
        ft.Text(f"Forças: {values(pokefruit.strength)}"),
        ft.Text(f"Evolução: {pokefruit.evolution or 'Não possui'}"),
        ft.Text(f"Voz: {pokefruit.voice or 'Não informada'}"),
    ]
    return ft.View(
        route="/detalhes",
        appbar=ft.AppBar(
            leading=ft.IconButton(icon=ft.Icons.ARROW_BACK, on_click=lambda e: page.go("/")),
            title=ft.Text("Detalhes do Pokefruit"),
        ),
        controls=[ft.Column(controls=[picture, *info], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=12)],
        padding=20,
    )
