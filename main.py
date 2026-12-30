from kivy.app import App
from kivy.lang import Builder
import json
import os

DB_FILE = "database.json"

DEFAULT_DB = {
    "What is your name?": "My name is BAYMAX. I was made by TAVONGA MADHAMBURE.",
    "Who made you?": "I was made by TAVONGA MADHAMBURE.",
    "Hi": "Hi! I am BAYMAX, made by TAVONGA MADHAMBURE."
}

if os.path.exists(DB_FILE):
    try:
        with open(DB_FILE, "r") as f:
            database = json.load(f)
    except:
        database = DEFAULT_DB.copy()
else:
    database = DEFAULT_DB.copy()

def save_database():
    with open(DB_FILE, "w") as f:
        json.dump(database, f, indent=4)

KV = '''
TabbedPanel:
    do_default_tab: False
    tab_width: self.width / 3

    TabbedPanelItem:
        text: "ASK"
        font_size: 32
        background_color: 0.9, 0.1, 0.1, 1
        BoxLayout:
            orientation: 'vertical'
            padding: 20
            spacing: 16
            Label:
                text: "BAYMAX"
                font_size: 64
                bold: True
                color: 0.9, 0.1, 0.1, 1
                size_hint_y: None
                height: 80
            Label:
                text: "MADE BY TAVONGA MADHAMBURE"
                font_size: 28
                bold: True
                color: 0, 0, 0, 1
                size_hint_y: None
                height: 40
                text_size: self.width, None
                halign: 'center'
            Label:
                text: "Ask me anything:"
                font_size: 34
                bold: True
                size_hint_y: None
                height: 50
            TextInput:
                id: question_input
                hint_text: "Type your question here..."
                font_size: 34
                size_hint_y: None
                height: 90
                multiline: False
            Button:
                text: "ASK  >"
                font_size: 38
                bold: True
                size_hint_y: None
                height: 90
                background_color: 0.9, 0.1, 0.1, 1
                on_press: app.ask_question()
            ScrollView:
                Label:
                    id: answer_label
                    text: "Hi! I am BAYMAX.\\nMade by TAVONGA MADHAMBURE."
                    font_size: 36
                    bold: True
                    halign: 'center'
                    valign: 'top'
                    text_size: self.width, None
                    size_hint_y: None
                    height: self.texture_size[1]

    TabbedPanelItem:
        text: "TEACH ME"
        font_size: 32
        background_color: 0, 0.8, 0.3, 1
        BoxLayout:
            orientation: 'vertical'
            padding: 20
            spacing: 16
            Label:
                text: "Teach BAYMAX"
                font_size: 44
                bold: True
                color: 0, 0.6, 0, 1
                size_hint_y: None
                height: 65
            Label:
                text: "If BAYMAX doesn't know, teach it here."
                font_size: 30
                size_hint_y: None
                height: 50
                text_size: self.width, None
                halign: 'center'
            TextInput:
                id: new_question
                hint_text: "New Question"
                font_size: 34
                size_hint_y: None
                height: 90
                multiline: False
            TextInput:
                id: new_answer
                hint_text: "Answer"
                font_size: 34
                size_hint_y: None
                height: 130
                multiline: True
            Button:
                text: "SAVE TO BRAIN"
                font_size: 34
                bold: True
                size_hint_y: None
                height: 90
                background_color: 0, 0.8, 0.3, 1
                on_press: app.teach_new()
            Label:
                id: teach_label
                text: ""
                font_size: 32
                bold: True
                halign: 'center'
                text_size: self.width, None

    TabbedPanelItem:
        text: "ALL"
        font_size: 32
        background_color: 1, 0.6, 0, 1
        BoxLayout:
            orientation: 'vertical'
            padding: 20
            spacing: 16
            Label:
                text: "What BAYMAX Knows"
                font_size: 38
                bold: True
                size_hint_y: None
                height: 60
            Button:
                text: "SHOW ALL QUESTIONS"
                font_size: 34
                bold: True
                size_hint_y: None
                height: 90
                background_color: 1, 0.6, 0, 1
                on_press: app.show_all()
            ScrollView:
                Label:
                    id: all_label
                    text: "Press the button above"
                    font_size: 32
                    bold: True
                    size_hint_y: None
                    height: self.texture_size[1]
                    text_size: self.width, None
                    halign: 'left'
                    valign: 'top'
'''

class BaymaxApp(App):
    def build(self):
        self.title = "BAYMAX - BY TAVONGA MADHAMBURE"
        self.root = Builder.load_string(KV)
        return self.root
    def ask_question(self):
        q = self.root.ids.question_input.text.strip()
        if not q:
            self.root.ids.answer_label.text = "Please type a question first."
            return
        answer = database.get(q)
        if not answer:
            for k, v in database.items():
                if k.lower() == q.lower():
                    answer = v
                    break
        if answer:
            self.root.ids.answer_label.text = answer
        else:
            self.root.ids.answer_label.text = "I don't know that one yet. Go to TEACH ME and teach me!"
    def teach_new(self):
        q = self.root.ids.new_question.text.strip()
        a = self.root.ids.new_answer.text.strip()
        if not q or not a:
            self.root.ids.teach_label.text = "Please fill both boxes."
            return
        database[q] = a
        save_database()
        self.root.ids.teach_label.text = f"Saved! Now I know: {q}"
        self.root.ids.new_question.text = ""
        self.root.ids.new_answer.text = ""
    def show_all(self):
        text = f"I know {len(database)} things:\\n\\n"
        for q in sorted(database.keys()):
            text += f"- {q}\\n"
        self.root.ids.all_label.text = text

if __name__ == "__main__":
    BaymaxApp().run()
