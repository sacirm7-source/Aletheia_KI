import tkinter as tk
from tkinter import scrolledtext


class GUI:


    def __init__(
        self,
        chatbot,
        suche,
        promptbuilder
    ):

        self.chatbot = chatbot
        self.suche = suche
        self.promptbuilder = promptbuilder


        print(
            "GUI geladen"
        )



    def frage_senden(self):

        frage = self.eingabe.get()


        if frage.strip() == "":
            return


        self.antwort_feld.insert(
            tk.END,
            "\nDu: " + frage + "\n\nBot: "
        )


        self.eingabe.delete(
            0,
            tk.END
        )


        treffer = self.suche.suchen(
            frage
        )


        prompt = self.promptbuilder.bauen(
            frage,
            treffer
        )


        for wort in self.chatbot.stream_antworten(
            prompt
        ):

            self.antwort_feld.insert(
                tk.END,
                wort
            )


            self.antwort_feld.see(
                tk.END
            )


        self.antwort_feld.insert(
            tk.END,
            "\n\n"
        )



    def starten(self):

        fenster = tk.Tk()


        fenster.title(
            "Assist Schreib KI"
        )


        fenster.geometry(
            "800x600"
        )


        self.antwort_feld = scrolledtext.ScrolledText(
            fenster,
            wrap=tk.WORD,
            width=90,
            height=30
        )


        self.antwort_feld.pack(
            padx=10,
            pady=10
        )


        self.eingabe = tk.Entry(
            fenster,
            width=80
        )


        self.eingabe.pack(
            padx=10,
            pady=5
        )


        button = tk.Button(
            fenster,
            text="Frage an Bot",
            command=self.frage_senden
        )


        button.pack(
            pady=5
        )


        fenster.mainloop()