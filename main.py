from __future__ import annotations

import json
import os
from typing import Any
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.uix.widget import Widget
from kivy.utils import platform
from kivymd.app import MDApp
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton
from kivymd.uix.list import OneLineListItem, MDList
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.scrollview import MDScrollView

if platform not in ("android", "ios"):
    Window.size = (360, 640)

KV = '''
MDBoxLayout:
    orientation: 'vertical'
    md_bg_color: 0.96, 0.93, 0.99, 1

    MDTopAppBar:
        title: "Pamela Baño 💜"
        elevation: 1
        md_bg_color: 0.62, 0.36, 0.82, 1
        specific_text_color: 1, 1, 1, 1
        right_action_items: [["history", lambda x: app.mostrar_historial()]]

    MDBoxLayout:
        size_hint_y: 0.30
        padding: dp(16)

        MDCard:
            orientation: 'vertical'
            padding: dp(18)
            spacing: dp(4)
            radius: [24, 24, 24, 24]
            elevation: 2
            md_bg_color: 1, 1, 1, 1

            MDLabel:
                id: lbl_expresion
                text: ""
                halign: "right"
                font_style: "H6"
                theme_text_color: "Custom"
                text_color: 0.58, 0.42, 0.72, 1

            MDLabel:
                id: lbl_resultado
                text: "0"
                halign: "right"
                font_style: "H3"
                bold: True
                theme_text_color: "Custom"
                text_color: 0.28, 0.10, 0.45, 1

    MDGridLayout:
        cols: 4
        spacing: dp(10)
        padding: dp(14)
        size_hint_y: 0.70

        MDRaisedButton:
            text: "C"
            size_hint: 1, 1
            font_size: "20sp"
            bold: True
            elevation: 1
            md_bg_color: 0.76, 0.25, 0.52, 1
            text_color: 1, 1, 1, 1
            on_release: app.limpiar()
        MDRaisedButton:
            text: "⌫"
            size_hint: 1, 1
            font_size: "20sp"
            elevation: 1
            md_bg_color: 0.85, 0.75, 0.95, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.borrar_ultimo()
        MDRaisedButton:
            text: "÷"
            size_hint: 1, 1
            font_size: "24sp"
            bold: True
            elevation: 1
            md_bg_color: 0.62, 0.36, 0.82, 1
            text_color: 1, 1, 1, 1
            on_release: app.agregar_caracter("/")
        MDRaisedButton:
            text: "×"
            size_hint: 1, 1
            font_size: "24sp"
            bold: True
            elevation: 1
            md_bg_color: 0.62, 0.36, 0.82, 1
            text_color: 1, 1, 1, 1
            on_release: app.agregar_caracter("*")

        MDRaisedButton:
            text: "7"
            size_hint: 1, 1
            font_size: "21sp"
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter("7")
        MDRaisedButton:
            text: "8"
            size_hint: 1, 1
            font_size: "21sp"
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter("8")
        MDRaisedButton:
            text: "9"
            size_hint: 1, 1
            font_size: "21sp"
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter("9")
        MDRaisedButton:
            text: "−"
            size_hint: 1, 1
            font_size: "24sp"
            bold: True
            elevation: 1
            md_bg_color: 0.62, 0.36, 0.82, 1
            text_color: 1, 1, 1, 1
            on_release: app.agregar_caracter("-")

        MDRaisedButton:
            text: "4"
            size_hint: 1, 1
            font_size: "21sp"
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter("4")
        MDRaisedButton:
            text: "5"
            size_hint: 1, 1
            font_size: "21sp"
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter("5")
        MDRaisedButton:
            text: "6"
            size_hint: 1, 1
            font_size: "21sp"
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter("6")
        MDRaisedButton:
            text: "+"
            size_hint: 1, 1
            font_size: "24sp"
            bold: True
            elevation: 1
            md_bg_color: 0.62, 0.36, 0.82, 1
            text_color: 1, 1, 1, 1
            on_release: app.agregar_caracter("+")

        MDRaisedButton:
            text: "1"
            size_hint: 1, 1
            font_size: "21sp"
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter("1")
        MDRaisedButton:
            text: "2"
            size_hint: 1, 1
            font_size: "21sp"
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter("2")
        MDRaisedButton:
            text: "3"
            size_hint: 1, 1
            font_size: "21sp"
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter("3")
        MDRaisedButton:
            text: "="
            size_hint: 1, 1
            font_size: "24sp"
            bold: True
            elevation: 2
            md_bg_color: 0.45, 0.18, 0.72, 1
            text_color: 1, 1, 1, 1
            on_release: app.calcular()

        MDRaisedButton:
            text: "0"
            size_hint: 1, 1
            font_size: "21sp"
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter("0")
        MDRaisedButton:
            text: "."
            size_hint: 1, 1
            font_size: "24sp"
            bold: True
            elevation: 1
            md_bg_color: 1, 1, 1, 1
            text_color: 0.28, 0.10, 0.45, 1
            on_release: app.agregar_caracter(".")
        MDWidget:
        MDWidget:
'''


class CalculadoraApp(MDApp):
    ARCHIVO_HISTORIAL = "historial.json"
    OPERADORES = ("+", "-", "*", "/")

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.expresion_actual: str = ""
        self.historial: list[str] = self.cargar_historial()
        self.dialogo_historial: MDDialog | None = None

    def _obtener_root(self) -> Widget | None:
        return self.root

    def _set_textos(self, resultado: str, expresion: str | None = None) -> None:
        root = self._obtener_root()
        if root is None:
            return
        ids = getattr(root, "ids", None)
        if not ids:
            return
        if expresion is not None and "lbl_expresion" in ids:
            ids["lbl_expresion"].text = expresion
        if "lbl_resultado" in ids:
            ids["lbl_resultado"].text = resultado

    def build(self) -> Widget:
        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Purple"
        self.theme_cls.accent_palette = "DeepPurple"
        return Builder.load_string(KV)

    def agregar_caracter(self, caracter: str) -> None:
        if (
            self.expresion_actual
            and self.expresion_actual[-1] in self.OPERADORES
            and caracter in self.OPERADORES
        ):
            self.expresion_actual = self.expresion_actual[:-1] + caracter
        else:
            self.expresion_actual += caracter
        self._set_textos(self.expresion_actual)

    def limpiar(self) -> None:
        self.expresion_actual = ""
        self._set_textos("0", expresion="")

    def borrar_ultimo(self) -> None:
        self.expresion_actual = self.expresion_actual[:-1]
        self._set_textos(self.expresion_actual if self.expresion_actual else "0")

    def calcular(self) -> None:
        if not self.expresion_actual:
            return

        try:
            resultado = eval(self.expresion_actual, {"__builtins__": None}, {})
            if isinstance(resultado, float) and resultado.is_integer():
                resultado = int(resultado)
            else:
                resultado = round(resultado, 8)

            resultado_str = str(resultado)
            registro = f"{self.expresion_actual} = {resultado_str}"

            self._set_textos(resultado_str, expresion=self.expresion_actual)
            self.guardar_en_historial(registro)
            self.expresion_actual = resultado_str

        except ZeroDivisionError:
            self._set_textos("Error: Div/0")
            self.expresion_actual = ""
        except Exception:
            self._set_textos("Error")
            self.expresion_actual = ""

    def cargar_historial(self) -> list[str]:
        if os.path.exists(self.ARCHIVO_HISTORIAL):
            try:
                with open(self.ARCHIVO_HISTORIAL, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if isinstance(data, list):
                        return [str(x) for x in data]
            except (json.JSONDecodeError, IOError):
                return []
        return []

    def guardar_en_historial(self, registro: str) -> None:
        self.historial.insert(0, registro)
        with open(self.ARCHIVO_HISTORIAL, "w", encoding="utf-8") as f:
            json.dump(self.historial, f, ensure_ascii=False, indent=4)

    def borrar_historial(self, *args: Any) -> None:
        self.historial.clear()
        if os.path.exists(self.ARCHIVO_HISTORIAL):
            os.remove(self.ARCHIVO_HISTORIAL)
        if self.dialogo_historial is not None:
            self.dialogo_historial.dismiss()

    def usar_item_historial(self, texto_item: str) -> None:
        resultado = texto_item.split("=")[-1].strip()
        self.expresion_actual = resultado
        self._set_textos(resultado)
        if self.dialogo_historial is not None:
            self.dialogo_historial.dismiss()

    def mostrar_historial(self) -> None:
        contenedor = MDBoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height="320dp"
        )
        scroll = MDScrollView()
        lista = MDList()

        if not self.historial:
            lista.add_widget(OneLineListItem(text="Historial de Pamela Baño vacío 💜"))
        else:
            for item in self.historial:
                lista.add_widget(
                    OneLineListItem(
                        text=item,
                        on_release=lambda _x, t=item: self.usar_item_historial(t)
                    )
                )

        scroll.add_widget(lista)
        contenedor.add_widget(scroll)

        self.dialogo_historial = MDDialog(
            title="Historial de Cálculos",
            type="custom",
            content_cls=contenedor,
            buttons=[
                MDFlatButton(
                    text="BORRAR TODO",
                    theme_text_color="Custom",
                    text_color=(0.76, 0.25, 0.52, 1),
                    on_release=self.borrar_historial
                ),
                MDFlatButton(
                    text="CERRAR",
                    theme_text_color="Custom",
                    text_color=(0.45, 0.18, 0.72, 1),
                    on_release=lambda _x: self.dialogo_historial.dismiss() if self.dialogo_historial else None
                ),
            ],
        )
        self.dialogo_historial.open()


if __name__ == "__main__":
    CalculadoraApp().run()
