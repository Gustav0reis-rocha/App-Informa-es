from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class MyApp(App):
    def build(self):
        self.layout = BoxLayout(
            orientation='vertical',
            padding = 20
            )
        self.nome_input = TextInput(hint_text='Informe seu nome')
        self.idade_input = TextInput(hint_text='Informe sua idade', input_filter='int')
        self.submit_button = Button(
            text='Enviar',
            background_color = (0.5, 0.4, 0.8, 1)
            )
        self.submit_button.bind(on_press=self.display_message)
        
        self.message_label = Label(text='')
        
        self.layout.add_widget(self.nome_input)
        self.layout.add_widget(self.idade_input)
        self.layout.add_widget(self.submit_button)
        self.layout.add_widget(self.message_label)
        
        return self.layout
    
    def display_message(self, instance):
        nome = self.nome_input.text
        try:
            idade = int(self.idade_input.text)
            if idade < 18:
                self.message_label.text = f'Olá, {nome}! Você é menor de idade.'
            elif idade >= 60:
                self.message_label.text = f'Olá, {nome}! Você é idoso e merece muito respeito ❤️.'
            else:
                self.message_label.text = f'Olá, {nome}! Você é maior de idade.'
        except ValueError:
            self.message_label.text = 'Por favor, insira uma idade válida.'

if __name__ == '__main__':
    MyApp().run()
