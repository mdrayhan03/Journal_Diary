from kivy.lang import Builder
from kivy.metrics import dp
from kivymd.app import MDApp

KV = '''
FloatLayout:
    MDButton:
        id: main_button
        text: "Click me"
        pos_hint: {"center_x": 0.5, "center_y": 0.7}
        on_release: app.show_popup(self)

    MDCard:
        id: popup_card
        size_hint: None, None
        size: dp(150), dp(100)
        pos: -1000, -1000  # hide off-screen initially
        elevation: 8
        padding: dp(10)
        orientation: "vertical"
        spacing: dp(5)
        MDButton:
            text: "Option 1"
            on_release: app.hide_popup()
        MDButton:
            text: "Option 2"
            on_release: app.hide_popup()
'''

class ExampleApp(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def show_popup(self, btn):
        popup = self.root.ids.popup_card
        # Show popup just below the button
        popup.pos = (btn.x, btn.y - popup.height)
        popup.opacity = 1

    def hide_popup(self):
        popup = self.root.ids.popup_card
        popup.pos = (-1000, -1000)  # hide off-screen
        popup.opacity = 0

ExampleApp().run()
