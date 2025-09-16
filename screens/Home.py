from kivy.uix.screenmanager import Screen
from kivymd.uix.list import MDListItem
from kivymd.uix.card import MDCard
from kivy.properties import StringProperty

from kivy.metrics import dp

from kivy.lang import Builder

# Builder.load_file("kvs/Home.kv")

class FileItemList(MDListItem):
    icon = StringProperty()
    text = StringProperty()

    def tr(self):
        print("3dot")

class FileItemCard(MDCard):
    icon = StringProperty()
    text = StringProperty()

    def tr(self):
        print("3dot")

class HomeScreen(Screen) :
    # def add_icon_item(self, name_icon):
    #     self.ids.rv.data = []
    #     self.ids.rv.data.append(
    #         {
    #             "viewclass": "FileItem",
    #             "icon": name_icon,
    #             "text": name_icon,
    #             "callback": lambda x: x,
    #         }
    #     )
    
    # def adding(self) :
    #     print("Click")        
    #     for name_icon in ["account", "cog", "home"]:
    #         self.add_icon_item(name_icon)
    # def set_list_md_icons(self):
    #     '''Builds a list of icons for the screen MDIcons.'''

    #     def add_icon_item(name_icon):
    #         self.ids.rv.data.append(
    #             {
    #                 "viewclass": "FileItemCard",
    #                 "icon": name_icon,
    #                 "text": name_icon,
    #                 "callback": lambda x: x,
    #             }
    #         )

    #     self.ids.rv.data = []
    #     for name_icon in md_icons.keys():        
    #         add_icon_item(name_icon)
    
    # def on_kv_post(self, base_widget):
    #     # Initialize with list layout
    #     self.set_list_view()
    #     # Add dummy data
    #     self.ids.rv.data = [{"text": f"Item {i+1}"} for i in range(20)]

    # def set_list_view(self):
    #     self.ids.rv.layout_manager = RecycleBoxLayout(
    #         orientation='vertical',
    #         default_size=(None, dp(48)),
    #         default_size_hint=(1, None),
    #         size_hint_y=None,
    #         height=self.ids.rv.height,
    #         spacing=dp(10)
    #     )
    #     self.ids.rv.refresh_from_data()

    # def set_grid_view(self):
    #     self.ids.rv.layout_manager = RecycleGridLayout(
    #         cols=3,
    #         default_size=(None, dp(120)),
    #         default_size_hint=(1, None),
    #         size_hint_y=None,
    #         height=self.ids.rv.height,
    #         spacing=dp(10)
    #     )
    #     self.ids.rv.refresh_from_data()

    def on_kv_post(self, base_widget):
        # Default → List view
        self.set_list_view()
        

    def set_list_view(self):
        self.ids.rv.data = []
        self.ids.rv.data = [{"viewclass": "FileItemList", "text": f"Item {i+1}"} for i in range(20)]
        self.ids.rv.layout_manager = self.ids.box_layout
        self.ids.rv.refresh_from_data()

    # def set_grid_view(self):
    #     self.ids.rv.data = []
    #     self.ids.rv.data = [{"viewclass": "FileItemCard", "text": f"Item {i+1}"} for i in range(20)]
    #     self.ids.rv.layout_manager = self.ids.grid_layout
    #     self.ids.rv.refresh_from_data()