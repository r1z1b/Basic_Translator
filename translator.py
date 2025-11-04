import PySimpleGUI as sg
from googletrans import Translator

# Set theme

sg.theme('DarkBlue3')

translator = Translator()

# Layout

layout = [
[sg.Text("Enter Text:", size=(12,1)), sg.Multiline(size=(50, 5), key='-INPUT-')],
[sg.Text("Select Language:", size=(12,1)), sg.Combo(
['English', 'Spanish', 'French', 'German'], default_value='English', key='-LANG-')],
[sg.Button("Translate", size=(12,1)), sg.Button("Clear", size=(12,1))],
[sg.Text("Detected Language:", size=(12,1), key='-DETECT-')],
[sg.Text("Translation:", size=(12,1)), sg.Multiline(size=(50, 5), key='-OUTPUT-', disabled=True)]
]

window = sg.Window("Auto Language Translator", layout, finalize=True)

# Event loop

while True:
event, values = window.read()
if event == sg.WINDOW_CLOSED:
break

```
if event == "Translate":
    text = values['-INPUT-'].strip()
    if text == "":
        sg.popup("Please enter text to translate.", title="Warning")
        continue
    detected = translator.detect(text).lang
    translation = translator.translate(text, dest=values['-LANG-'].lower()).text
    window['-DETECT-'].update(f"Detected Language: {detected}")
    window['-OUTPUT-'].update(translation)

if event == "Clear":
    window['-INPUT-'].update('')
    window['-OUTPUT-'].update('')
    window['-DETECT-'].update("Detected Language:")
```

window.close()
