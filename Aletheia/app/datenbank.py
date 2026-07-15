import os
import chromadb


class Datenbank:

    def __init__(self):

        basis_ordner = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

        datenbank_pfad = os.path.join(
            basis_ordner,
            "datenbank"
        )

        self.client = chromadb.PersistentClient(
            path=datenbank_pfad
        )

        self.sammlung = self.client.get_or_create_collection(
            name="uni_texte"
        )

        print("Datenbank geladen")


    def speichern(
        self,
        text,
        embedding,
        id,
        metadaten=None
    ):

        self.sammlung.add(
            ids=[id],
            documents=[text],
            embeddings=[embedding],
            metadatas=[metadaten or {}]
        )


    def suchen(
        self,
        embedding,
        anzahl=5
    ):

        ergebnis = self.sammlung.query(
            query_embeddings=[embedding],
            n_results=anzahl
        )

        return ergebnis