from kivy.config import Config
Config.set("graphics", "width", "360")
Config.set("graphics", "height", "640")
# Config.set("graphics", "resizable", "0")
# Config.set("graphics", "fullscreen", "auto")
# Config.set("graphics", "resizable", "0")
# Config.set("input", "mouse", "mouse,multitouch_on_demand")

from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.properties import StringProperty
from kivymd.uix.navigationbar import MDNavigationBar, MDNavigationItem
from kivy.clock import Clock
from kivy.lang import Builder

from screens.Home import HomeScreen
from screens.Write import WriteScreen

from kivy.core.window import Window

# Set background to dark gray
# Window.clearcolor = (0.1, 0.1, 0.1, 0.1)

Builder.load_file("kvs/main.kv")

class BaseScreen(Screen) :
    pass

class MainApplication(MDApp) :
    theme = StringProperty("Dark")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = "Journal Diary"
    
    def on_switch_tabs(
        self,
        bar: MDNavigationBar,
        item: MDNavigationItem,
        item_icon: str,
        item_text: str,
    ):
        # self.root.ids.screen_manager.current = item_text
        print(item_text, item_icon)

    def build(self):
    
        self.theme_cls.theme_style = "Dark"  # or "Light"
        self.theme_cls.primary_palette = "Olive"  # e.g. "Red", "Green", "Blue", "Purple"
        self.theme_cls.accent_palette = "Indigo"  # Accent color
        self.theme_cls.primary_hue = "500"

        sm = ScreenManager()        
        sm.add_widget(BaseScreen(name="base"))
        sm.add_widget(WriteScreen(name="write"))
        # sm.add_widget(HomeScreen(name="home"))

        return sm
    
    def screenswitch(self, screen) :
        self.root.current = screen

if __name__ == "__main__" :
    MainApplication().run()