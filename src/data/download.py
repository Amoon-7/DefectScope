"""
Téléchargement et préparation du dataset MVTec AD.

TODO:
- Télécharger MVTec AD (https://www.mvtec.com/company/research/datasets/mvtec-ad)
  ou utiliser `anomalib.data` qui sait le télécharger automatiquement.
- Ranger les images sous data/raw/mvtec_ad/<category>/{train,test,ground_truth}
- Versionner avec DVC : `dvc add data/raw/mvtec_ad`
"""


def download_mvtec(category: str, root: str = "data/raw/mvtec_ad") -> None:
    raise NotImplementedError("TODO: télécharger/extraire MVTec AD pour la catégorie donnée")


if __name__ == "__main__":
    download_mvtec(category="bottle")
