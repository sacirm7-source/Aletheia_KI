
from sentence_transformers import SentenceTransformer

from app.datenbank import Datenbank


class Suchmaschine:


    def __init__(self):

        self.modell = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.datenbank = Datenbank()

        print(
            "Suchmaschine geladen"
        )


    def suchen(
        self,
        frage,
        anzahl=5
    ):

        print(
            f"Suche nach: {frage}"
        )


        print(
            "Erstelle Embedding..."
        )


        embedding = self.modell.encode(
            frage
        ).tolist()


        print(
            "Embedding erstellt"
        )


        print(
            "Frage Datenbank..."
        )


        ergebnis = self.datenbank.suchen(
            embedding,
            anzahl
        )


        print(
            "Datenbank Antwort erhalten"
        )


        treffer = []


        dokumente = ergebnis["documents"][0]

        metadaten = ergebnis["metadatas"][0]

        distanzen = ergebnis["distances"][0]


        print(
            f"{len(dokumente)} Dokumente gefunden"
        )


        for dokument, meta, distanz in zip(
            dokumente,
            metadaten,
            distanzen
        ):

            treffer.append(
                {
                    "text": dokument,

                    "quelle": meta.get(
                        "quelle",
                        "Unbekannt"
                    ),

                    "seite": meta.get(
                        "seite",
                        "?"
                    ),

                    "distanz": round(
                        distanz,
                        4
                    )
                }
            )


        print(
            "Treffer aufgebaut"
        )


        return treffer