from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

Window.clearcolor = get_color_from_hex("#101525")

class StoryStudio(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=15, spacing=12)
        title = Label(text="[b]2D STORY AI STUDIO[/b]", markup=True, font_size=25, size_hint_y=None, height=60)
        root.add_widget(title)
        root.add_widget(Label(text="Create your animated story", size_hint_y=None, height=30))
        self.story = TextInput(hint_text="Write your story here...", multiline=True, size_hint_y=0.35)
        root.add_widget(self.story)
        self.preview = Label(text="Your character will appear here", font_size=20)
        root.add_widget(self.preview)
        generate = Button(text="GENERATE STORY", size_hint_y=None, height=55)
        generate.bind(on_press=self.generate_story)
        root.add_widget(generate)
        self.lipsync = Button(text="ADVANCED LIP-SYNC", size_hint_y=None, height=55)
        self.lipsync.bind(on_press=self.animate_character)
        root.add_widget(self.lipsync)
        return root

    def generate_story(self, instance):
        if self.story.text.strip():
            self.preview.text = "Story ready!\n" + self.story.text[:150]
        else:
            self.preview.text = "Please write a story first."

    def animate_character(self, instance):
        self.preview.text = "Character preview\nLip-sync engine: awaiting audio integration"

if __name__ == "__main__":
    StoryStudio().run()