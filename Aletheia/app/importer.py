import os
import glob
import fitz
import pytesseract

from PIL import Image
from sentence_transformers import SentenceTransformer

from app.datenbank import Datenbank


pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


class PDFImporter:


    def __init__(self):

        self.modell = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.datenbank = Datenbank()

        print("PDF Importer geladen")



    def seiten_lesen(self, pfad):

        dokument = fitz.open(pfad)

        seiten = []


        for nummer, seite in enumerate(dokument):

            text = seite.get_text()


            if len(text.strip()) < 100:

                print(
                    f"OCR Seite {nummer + 1}"
                )

                bild = seite.get_pixmap(
                    dpi=300
                )


                image = Image.frombytes(
                    "RGB",
                    [
                        bild.width,
                        bild.height
                    ],
                    bild.samples
                )


                text = pytesseract.image_to_string(
                    image,
                    lang="deu"
                )


            seiten.append(
                {
                    "seite": nummer + 1,
                    "text": text
                }
            )


        return seiten



    def text_aufteilen(
        self,
        seite_text,
        groesse=800
    ):

        abschnitte = []


        text = seite_text["text"]

        seite = seite_text["seite"]


        for i in range(
            0,
            len(text),
            groesse
        ):

            abschnitte.append(
                {
                    "text": text[i:i+groesse],
                    "seite": seite
                }
            )


        return abschnitte



    def importieren(self, pfad):

        print(
            f"Importiere: {pfad}"
        )


        seiten = self.seiten_lesen(
            pfad
        )


        alle_abschnitte = []


        for seite in seiten:

            abschnitte = self.text_aufteilen(
                seite
            )

            alle_abschnitte.extend(
                abschnitte
            )


        print(
            f"Abschnitte erstellt: {len(alle_abschnitte)}"
        )


        texte = []


        for abschnitt in alle_abschnitte:

            texte.append(
                abschnitt["text"]
            )


        embeddings = self.modell.encode(
            texte
        )


        dateiname = os.path.basename(
            pfad
        )


        for nummer, abschnitt in enumerate(alle_abschnitte):

            self.datenbank.speichern(

                text=abschnitt["text"],

                embedding=embeddings[nummer].tolist(),

                id=f"{dateiname}_{nummer}",

                metadaten={
                    "quelle": dateiname,
                    "seite": abschnitt["seite"],
                    "typ": "buch"
                }

            )


        print(
            f"Import abgeschlossen: {dateiname}"
        )


        print(
            "Einträge Datenbank:",
            self.datenbank.sammlung.count()
        )



    def importiere_alle_pdfs(self):


        basis_ordner = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )


        quellen_ordner = os.path.join(
            basis_ordner,
            "Quellen"
        )


        pdf_dateien = glob.glob(
            os.path.join(
                quellen_ordner,
                "*.pdf"
            )
        )


        print(
            f"{len(pdf_dateien)} PDF(s) gefunden."
        )


        for pdf in pdf_dateien:

            dateiname = os.path.basename(
                pdf
            )


            vorhandene = self.datenbank.sammlung.get(
                where={
                    "quelle": dateiname
                }
            )


            if len(vorhandene["ids"]) > 0:

                print(
                    f"Überspringe bereits importierte Datei: {dateiname}"
                )

                continue


            self.importieren(
                pdf
            )