from kivy.uix.screenmanager import Screen
from kivy.animation import Animation
from kivy.metrics import dp
from kivy.uix.textinput import TextInput
from kivymd.uix.fitimage import FitImage
from kivymd.uix.textfield import MDTextField, MDTextFieldHintText
from kivy.properties import NumericProperty, StringProperty, OptionProperty

class CustomFullTextInput(TextInput) :
    pass

class CustomTextInput(TextInput) :
    side = OptionProperty("Left", options=["Left", "Right"])

class CustomFullFitImage(FitImage) :
    pass

class CustomFitImage(FitImage) :
    side = OptionProperty("Left", options=["Left", "Right"])    

class WriteScreen(Screen) :
    element_lst = list()
    mainbox = ""

    def widget_add(self, widget) :
        self.element_lst.append(widget)
        self.mainbox.add_widget(widget)

    def on_kv_post(self, base_widget):
        self.mainbox = self.ids.mainedit

        field = MDTextField(MDTextFieldHintText(text="Journal Title"))
        self.element_lst.append(field)
        self.mainbox.add_widget(field)

    def add_full_img(self) :
        self.widget_add(CustomFullFitImage())

    def add_left_img(self) :
        img = CustomFitImage(side="Left")
        img.size_hint_x = 0.5
        self.widget_add(img)

        txt = CustomTextInput(side="Right")
        txt.size_hint_x = 0.5
        self.widget_add(txt)

    def add_right_img(self) :
        txt = CustomTextInput(side="Right")
        txt.size_hint_x = 0.5
        self.widget_add(txt)

        img = CustomFitImage(side="Left")
        img.size_hint_x = 0.5
        self.widget_add(img)        

    def openlayout(self, val) :
        dict = {
            "textoptions" : 100 ,
            "imageoptions" : 50 ,
            "videooptions" : 50 ,
            "musicoptions" : 50 ,
            # "canvasoptions" : 50 ,
        }
        
        optionids = list(dict.keys())

        for ele in optionids :
            if self.ids[ele] == self.ids[val] :
                if self.ids[val].height == 0 :
                    anim = Animation(height=dp(dict[val]), opacity=1, d=0.3, t="out_quad")
                    anim.start(self.ids[val])
                
                else :
                    anim = Animation(height=0, opacity=0, d=0.3, t="out_quad")
                    anim.start(self.ids[ele])
            else :
                anim = Animation(height=0, opacity=0, d=0.3, t="out_quad")
                anim.start(self.ids[ele])