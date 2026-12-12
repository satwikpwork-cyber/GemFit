from PIL import Image
import configparser
import os

IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp")
CATEGORIES = ("models", "chokers", "shortNecklaces", "longNecklaces")


def getImages(nImages: int, assetsDir: str = None) -> dict[str, list[str]]:
    """
    Collects example images from the local assets folder.

    The folder holds one sub-folder per category: models, chokers,
    shortNecklaces and longNecklaces. Necklace images should be PNGs with a
    transparent background. The folder defaults to [STORAGE] assetsDir in
    config.ini and can be overridden with the GEMFIT_ASSETS_DIR environment
    variable.

    Args:
        nImages (int): The maximum number of images to return per category.
        assetsDir (str, optional): Path of the assets folder.

    Returns:
        dict[str, list[str]]: For each category, a sorted list of image file paths.
    """
    if assetsDir is None:
        assetsDir = os.environ.get(
            "GEMFIT_ASSETS_DIR",
            getConfig("config.ini").get("STORAGE", "assetsDir", fallback = "assets"),
        )

    extractedData = {}
    for category in CATEGORIES:
        folder = os.path.join(assetsDir, category)
        files = sorted(os.listdir(folder)) if os.path.isdir(folder) else []
        extractedData[category] = [
            os.path.join(folder, f) for f in files if f.lower().endswith(IMAGE_EXTENSIONS)
        ][:nImages]

    return extractedData



def getConfig(path: str):
    """
    Load configuration from a specified file.

    Args:
        path (str): The path to the configuration file.

    Returns:
        ConfigParser: The loaded configuration object.
    """
    config = configparser.ConfigParser()
    config.read(path)
    return config