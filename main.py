from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class MyFirstApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        self.label = Label(text="Welcome to Mohamed's App!", font_size='24sp')
        layout.add_widget(self.label)
        
        self.text_input = TextInput(hint_text='Enter your name here', multiline=False, font_size='18sp')
        layout.add_widget(self.text_input)
        
        btn = Button(text='Click Me!', font_size='20sp', size_hint=(1, 0.5))
        btn.bind(on_press=self.on_button_click)
        layout.add_widget(btn)
        
        return layout

    def on_button_click(self, instance):
        name = self.text_input.text
        if name:
            self.label.text = f"Hello {name}!"
        else:
            self.label.text = "Please enter your name first."

if __name__ == '__main__':
    MyFirstApp().run()
