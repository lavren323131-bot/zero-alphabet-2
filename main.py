from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout

ONE = "\u1160"
ZERO = "\u200b"
SEP = "\u2060"

ALPHABET = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

CODES = {c: i + 1 for i, c in enumerate(ALPHABET)}
CODES.update({" ": 34, ",": 35, ".": 36, "?": 37, "!": 38})
REVERSE = {v: k for k, v in CODES.items()}

def encrypt(text):
    blocks = []
    for char in text.upper():
        if char not in CODES:
            raise ValueError(f"Неизвестный символ: {char}")
        bits = format(CODES[char], "06b")
        blocks.append("".join(ONE if b == "1" else ZERO for b in bits))
    return SEP.join(blocks)

def decrypt(text):
    blocks = [b for b in text.split(SEP) if b]
    result = []

    for i, block in enumerate(blocks):
        if len(block) != 6:
            raise ValueError(f"Ошибка в блоке {i + 1}")

        bits = ""
        for char in block:
            if char == ONE:
                bits += "1"
            elif char == ZERO:
                bits += "0"
            else:
                raise ValueError("Посторонний символ")

        number = int(bits, 2)
        if number not in REVERSE:
            raise ValueError("Неизвестный код")

        result.append(REVERSE[number])

    return "".join(result)


KV = """
<MainScreen>:
    orientation: "vertical"
    padding: 16
    spacing: 10

    Label:
        text: "Нулевой алфавит 2.0"
        font_size: "24sp"
        size_hint_y: None
        height: "55dp"

    Spinner:
        id: mode
        text: "Шифрование"
        values: ["Шифрование", "Расшифровка"]
        size_hint_y: None
        height: "48dp"

    TextInput:
        id: source
        hint_text: "Введи обычный текст или шифр"
        multiline: True

    Button:
        text: "Выполнить"
        size_hint_y: None
        height: "52dp"
        on_release: root.process()

    TextInput:
        id: output
        hint_text: "Результат"
        readonly: True
        multiline: True

    Button:
        text: "Очистить"
        size_hint_y: None
        height: "48dp"
        on_release: root.clear_all()
"""

class MainScreen(BoxLayout):
    def process(self):
        try:
            if self.ids.mode.text == "Шифрование":
                result = encrypt(self.ids.source.text)
            else:
                result = decrypt(self.ids.source.text)
            self.ids.output.text = result
        except Exception as error:
            self.ids.output.text = "Ошибка: " + str(error)

    def clear_all(self):
        self.ids.source.text = ""
        self.ids.output.text = ""

class ZeroAlphabetApp(App):
    def build(self):
        Builder.load_string(KV)
        return MainScreen()

ZeroAlphabetApp().run()
