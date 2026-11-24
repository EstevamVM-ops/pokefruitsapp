import flet as ft
import cv2
import flet_camera as fc
import numpy as np
import asyncio
PIC_IVAL = 1

@ft.control
class CameraWidget(ft.Container):
    def init(self):
        self.preview = ft.Camera(
            expannd = True,
            preview_enabled=True 
        )
        self.content = self.preview
        self.camera_initialized = False
        self.on_detect_qrcode = None
    def set_on_detect_qrcode(self, on_detect_qrcode):
        self.on_detect_qrcode = on_detect_qrcode
    def read_qrcode(self, on_detected_qrcode) -> 'str|None':
        buf = np.frombuffer(jpeg_bytes, dtype=np.int8)
        img = cv2.imdecode(buf , cv2.IMREAD_COlOR)
        if img is None:
            return None
        detector = cv2.QRCodeDetector()
        data = detector.detectAndDecode(img)[0]
        if data:
            return data
        return None
    async def init_camera(self):
        cameras = await self.preview.get_available_cameras()
        selected_camera = cameras[0]
        for cm in cameras:
            if cm.lens_direction == fc.CameraLensDirection.BACK:
                selected_camera = cm
        await self.preview.initialize(
            description=selected_camera,
            resolution_preset=fc.ResolutionPreset.MEDIUM,
            enable_audio=False,
            image_format_grou=fc.ImageFormatGroup.JPEG
        )
        self.camera_initialized = True
    async def capture_qrcode(self):
        while True:
            if(self.camera_initialized and self.on_detect_qrcode):
                jpeg_bytes = await self.preview.take_picture()
                data = self.read_qrcode(jpeg_bytes)
                if data:
                     self.on_detect_qrcode(data)
                else:
                    self.on_detect_qrcode('Nenhum')
                                  
            await asyncio.sleep(PIC_IVAL)
    async def run(self):
        self.page.run_task(self.capture_qrcode)
        await self.init_camera()

@ft.control
class MainScreen(ft.Container):
    def init(self):
        self.camera = CameraWidget()
        self.read_btn = ft.Button('Ler', on_click=self)
        self.qr_content = ft.Text(value = 'Nenhum')
        self.qr_content =  ft. Column(
            controls=[
                self.camera,
                self.read_btn,
                self.qr_content
            ]
        )
        async def on_click_read_btn(self, e):
            await self.camera.run()
        def om_detect_qrcode(self, data:str):
            self.qr_content.value =  data