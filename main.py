from pathlib import Path

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.popup import Popup


class MyFirstApp(App):
    title = "My first app"

    def build(self):
        Window.clearcolor = (0.06, 0.13, 0.16, 1)
        screen = BoxLayout(orientation="vertical", padding=dp(24), spacing=dp(14))
        screen.add_widget(Label(text=self.title, bold=True, font_size=sp(32)))
        for caption, action in [
            ("chào bạn", self.greet),
            ("ước mơ", self.show_house),
            ("thoát", self.exit_app),
        ]:
            button = Button(text=caption, size_hint_y=None, height=dp(54),
                            font_size=sp(20), background_normal="",
                            background_color=(0.13, 0.39, 0.40, 1))
            button.bind(on_release=action)
            screen.add_widget(button)
        return screen

    def show_dialog(self, title, content):
        panel = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(12))
        panel.add_widget(content)
        close = Button(text="Đóng", size_hint_y=None, height=dp(48))
        panel.add_widget(close)
        dialog = Popup(title=title, content=panel, size_hint=(0.9, 0.62))
        close.bind(on_release=dialog.dismiss)
        dialog.open()

    def greet(self, button):
        greeting = Label(text="cả thế giới chào bạn", font_size=sp(22),
                         halign="center", valign="middle")
        greeting.bind(size=greeting.setter("text_size"))
        self.show_dialog(button.text, greeting)

    def show_house(self, button):
        house = Path(__file__).with_name("house.png")
        self.show_dialog(button.text, Image(source=str(house), fit_mode="contain"))

    def exit_app(self, button):
        self.stop()


if __name__ == "__main__":
    MyFirstApp().run()
