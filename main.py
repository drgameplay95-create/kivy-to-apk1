from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.label import Label
from kivy.core.window import Window

Window.size = (380, 640)

# --- Helper Functions ---
def is_binary_string(s):
    s = s.strip()
    return all(ch in "01 " for ch in s) and len(s) > 0

def clean_binary(s):
    return ''.join(ch for ch in s if ch in "01")

def chunk_8bits(s):
    return [s[i:i+8] for i in range(0, len(s), 8)]

# --- Conversion Functions ---
def text_to_binary(text):
    if len(text) == 0:
        return " Input text is empty."
    return ' '.join(format(ord(c), '08b') for c in text)

def binary_to_text(binary):
    if len(binary.strip()) == 0:
        return " Binary input is empty."
    if not is_binary_string(binary):
        return " Only 0 and 1 are allowed."

    pure = clean_binary(binary)
    if len(pure) % 8 != 0:
        return f" Binary length must be a multiple of 8. Current length: {len(pure)}"

    try:
        return ''.join(chr(int(byte, 2)) for byte in chunk_8bits(pure))
    except:
        return " Invalid binary sequence."

def number_to_binary(num):
    num = num.strip()
    if len(num) == 0:
        return " Number input is empty."
    try:
        n = int(num)
        return ('-' if n < 0 else '') + bin(abs(n))[2:]
    except:
        return " Please enter a valid integer."

def binary_to_number(binary):
    if len(binary.strip()) == 0:
        return " Binary input is empty."
    if not is_binary_string(binary):
        return " Only 0 and 1 are allowed."
    pure = clean_binary(binary)
    try:
        return str(int(pure, 2))
    except:
        return " Failed to convert binary to number."

# --- UI ---
class BinaryApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=12, spacing=10)

        self.input = TextInput(
            hint_text="Enter text / number / binary...",
            multiline=False,
            font_size=16
        )
        layout.add_widget(self.input)

        self.spinner = Spinner(
            text="Text to Binary",
            values=("Text to Binary", "Binary to Text", "Number to Binary", "Binary to Number"),
            size_hint=(1, None),
            height=44
        )
        layout.add_widget(self.spinner)

        buttons = BoxLayout(orientation='horizontal', spacing=8, size_hint=(1, None), height=44)
        btn_convert = Button(text="Convert")
        btn_convert.bind(on_press=self.convert)

        btn_clear = Button(text="Clear")
        btn_clear.bind(on_press=self.clear)

        buttons.add_widget(btn_convert)
        buttons.add_widget(btn_clear)
        layout.add_widget(buttons)

        self.output = Label(
            text="Result will appear here.",
            font_size=16,
            halign="left",
            valign="top"
        )
        self.output.bind(size=self._update_text_width)
        layout.add_widget(self.output)

        return layout

    def _update_text_width(self, instance, value):
        self.output.text_size = (self.output.width, None)

    def convert(self, instance):
        inp = self.input.text
        mode = self.spinner.text

        if mode == "Text to Binary":
            res = text_to_binary(inp)
        elif mode == "Binary to Text":
            res = binary_to_text(inp)
        elif mode == "Number to Binary":
            res = number_to_binary(inp)
        elif mode == "Binary to Number":
            res = binary_to_number(inp)
        else:
            res = " Unknown mode."

        self.output.color = (1, 1, 1, 1)
        if res.startswith("error"):
            self.output.color = (1, 0.3, 0.3, 1)
        self.output.text = res

    def clear(self, instance):
        self.input.text = ""
        self.output.color = (1, 1, 1, 1)
        self.output.text = "Result will appear here."

if __name__ == "__main__":
    BinaryApp().run()