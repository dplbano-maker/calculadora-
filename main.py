import os
import json
from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp

Window.size = (360, 640)

KV = '''
<CalcButton@Button>:
    font_size: "22sp"
    bold: True
    background_normal: ""
    background_color: (0.18, 0.18, 0.18, 1)
    color: (1, 1, 1, 1)

<OpButton@CalcButton>:
    background_color: (0.13, 0.59, 0.95, 1)

BoxLayout:
    orientation: "vertical"
    canvas.before:
        Color:
            rgba: (0.07, 0.07, 0.07, 1)
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        size_hint_y: None
        height: dp(56)
        padding: [dp(16), 0, dp(12), 0]
        canvas.before:
            Color:
                rgba: (0.13, 0.59, 0.95, 1)
            Rectangle:
                pos: self.pos
                size: self.size

        Label:
            text: "Calculadora"
            font_size: "20sp"
            bold: True
            halign: "left"
            valign: "middle"
            text_size: self.size

        Button:
            text: "Historial"
            size_hint: (None, None)
            size: (dp(90), dp(36))
            pos_hint: {"center_y": 0.5}
            background_normal: ""
            background_color: (0.09, 0.46, 0.82, 1)
            bold: True
            on_release: app.mostrar_historial()

    BoxLayout:
        orientation: "vertical"
        size_hint_y: 0.30
        padding: dp(20)
        spacing: dp(5)

        Label:
            id: lbl_expresion
            text: ""
            halign: "right"
            valign: "bottom"
            font_size: "20sp"
            color: (0.7, 0.7, 0.7, 1)
            text_size: self.size

        Label:
            id: lbl_resultado
            text: "0"
            halign: "right"
            valign: "middle"
            font_size: "42sp"
            bold: True
            color: (1, 1, 1, 1)
            text_size: self.size

    GridLayout:
        cols: 4
        spacing: dp(8)
        padding: dp(12)
        size_hint_y: 0.70

        # Fila 1
        CalcButton:
            text: "C"
            background_color: (0.85, 0.25, 0.25, 1)
            on_release: app.limpiar()
        CalcButton:
            text: "DEL"
            background_color: (0.32, 0.32, 0.32, 1)
            on_release: app.borrar_ultimo()
        OpButton:
            text: "/"
            on_release: app.agregar_caracter("/")
        OpButton:
            text: "*"
            on_release: app.agregar_caracter("*")

        # Fila 2
        CalcButton:
            text: "7"
            on_release: app.agregar_caracter("7")
        CalcButton:
            text: "8"
            on_release: app.agregar_caracter("8")
        CalcButton:
            text: "9"
            on_release: app.agregar_caracter("9")
        OpButton:
            text: "-"
            on_release: app.agregar_caracter("-")

        # Fila 3
        CalcButton:
            text: "4"
            on_release: app.agregar_caracter("4")
        CalcButton:
            text: "5"
            on_release: app.agregar_caracter("5")
        CalcButton:
            text: "6"
            on_release: app.agregar_caracter("6")
        OpButton:
            text: "+"
            on_release: app.agregar_caracter("+")

        # Fila 4
        CalcButton:
            text: "1"
            on_release: app.agregar_caracter("1")
        CalcButton:
            text: "2"
            on_release: app.agregar_caracter("2")
        CalcButton:
            text: "3"
            on_release: app.agregar_caracter("3")
        CalcButton:
            text: "="
            background_color: (0.0, 0.59, 0.53, 1)
            on_release: app.calcular()

        # Fila 5
        CalcButton:
            text: "0"
            on_release: app.agregar_caracter("0")
        CalcButton:
            text: "."
            on_release: app.agregar_caracter(".")
        Widget:
        Widget:
'''


class CalculadoraApp(App):
    ARCHIVO_HISTORIAL = "historial.json"
    OPERADORES = ("+", "-", "*", "/")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.expresion_actual = ""
        self.historial = self.cargar_historial()
        self.popup_historial = None

    def build(self):
        self.title = "Calculadora"
        return Builder.load_string(KV)

    def agregar_caracter(self, caracter: str):
        if self.expresion_actual and self.expresion_actual[-1] in self.OPERADORES and caracter in self.OPERADORES:
            self.expresion_actual = self.expresion_actual[:-1] + caracter
        else:
            self.expresion_actual += caracter
        self.root.ids.lbl_resultado.text = self.expresion_actual

    def limpiar(self):
        self.expresion_actual = ""
        self.root.ids.lbl_expresion.text = ""
        self.root.ids.lbl_resultado.text = "0"

    def borrar_ultimo(self):
        self.expresion_actual = self.expresion_actual[:-1]
        self.root.ids.lbl_resultado.text = self.expresion_actual if self.expresion_actual else "0"

    def calcular(self):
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

            self.root.ids.lbl_expresion.text = self.expresion_actual
            self.root.ids.lbl_resultado.text = resultado_str

            self.guardar_en_historial(registro)
            self.expresion_actual = resultado_str

        except ZeroDivisionError:
            self.root.ids.lbl_resultado.text = "Error: Div/0"
            self.expresion_actual = ""
        except Exception:
            self.root.ids.lbl_resultado.text = "Error"
            self.expresion_actual = ""

    def cargar_historial(self) -> list[str]:
        if os.path.exists(self.ARCHIVO_HISTORIAL):
            try:
                with open(self.ARCHIVO_HISTORIAL, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []

    def guardar_en_historial(self, registro: str):
        self.historial.insert(0, registro)
        with open(self.ARCHIVO_HISTORIAL, "w", encoding="utf-8") as f:
            json.dump(self.historial, f, ensure_ascii=False, indent=4)

    def borrar_historial(self, *args):
        self.historial.clear()
        if os.path.exists(self.ARCHIVO_HISTORIAL):
            os.remove(self.ARCHIVO_HISTORIAL)
        if self.popup_historial:
            self.popup_historial.dismiss()

    def usar_item_historial(self, texto_item: str):
        resultado = texto_item.split("=")[-1].strip()
        self.expresion_actual = resultado
        self.root.ids.lbl_resultado.text = resultado
        if self.popup_historial:
            self.popup_historial.dismiss()

    def mostrar_historial(self):
        contenido = BoxLayout(orientation="vertical", spacing=dp(10), padding=dp(10))

        scroll = ScrollView()
        lista = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(6))
        lista.bind(minimum_height=lista.setter("height"))

        if not self.historial:
            lista.add_widget(
                Label(
                    text="No hay cálculos guardados.",
                    size_hint_y=None,
                    height=dp(44),
                    color=(0.8, 0.8, 0.8, 1),
                )
            )
        else:
            for item in self.historial:
                btn_item = Button(
                    text=item,
                    size_hint_y=None,
                    height=dp(44),
                    background_normal="",
                    background_color=(0.22, 0.22, 0.22, 1),
                    on_release=lambda btn, t=item: self.usar_item_historial(t),
                )
                lista.add_widget(btn_item)

        scroll.add_widget(lista)
        contenido.add_widget(scroll)

        botones_pie = BoxLayout(size_hint_y=None, height=dp(42), spacing=dp(10))
        btn_borrar = Button(
            text="BORRAR TODO",
            background_normal="",
            background_color=(0.85, 0.25, 0.25, 1),
            bold=True,
            on_release=self.borrar_historial,
        )
        btn_cerrar = Button(
            text="CERRAR",
            background_normal="",
            background_color=(0.35, 0.35, 0.35, 1),
            bold=True,
            on_release=lambda *args: self.popup_historial.dismiss(),
        )
        botones_pie.add_widget(btn_borrar)
        botones_pie.add_widget(btn_cerrar)
        contenido.add_widget(botones_pie)

        self.popup_historial = Popup(
            title="Historial de Cálculos",
            content=contenido,
            size_hint=(0.9, 0.7),
        )
        self.popup_historial.open()


if __name__ == "__main__":
    CalculadoraApp().run()