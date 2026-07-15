from app.gui import GUI
from app.chatbot import ChatBot
from app.datenbank import Datenbank
from app.importer import PDFImporter
from app.suche import Suchmaschine
from app.promptbuilder import PromptBuilder


def main():

    datenbank = Datenbank()

    importer = PDFImporter()
    importer.importiere_alle_pdfs()


    suche = Suchmaschine()

    prompts = PromptBuilder()

    chatbot = ChatBot()


    gui = GUI(
        chatbot,
        suche,
        prompts
    )


    gui.starten()



if __name__ == "__main__":
    main()