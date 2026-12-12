from src.components.necklaceTryOn import NecklaceTryOn
from src.components.clothingTryOn import ClothingTryOn
from PIL import Image
import gradio as gr

class Pipeline:
    """
    A pipeline for performing jewelry and clothing try-on operations.

    This class encapsulates the functionality for overlaying jewelry 
    and clothing on user images using the NecklaceTryOn and ClothingTryOn
    components.

    Attributes:
        necklaceTryOnObject (NecklaceTryOn): Instance for necklace try-on functionality.
        clothingTryOnObject (ClothingTryOn): Instance for clothing try-on functionality.
    """

    def __init__(self):
        """
        Initializes the Pipeline with instances of NecklaceTryOn and ClothingTryOn.

        This constructor sets up the necessary objects required for the 
        try-on functionalities.
        """
        self.necklaceTryOnObject = NecklaceTryOn()
        self.clothingTryOnObject = ClothingTryOn()

    def necklaceTryOn(self, image: Image.Image, jewellery: Image.Image) -> Image.Image:
        """
        Overlay a necklace image onto the user's image.

        Args:
            image (Image.Image): The user's image, ideally captured in a standing position.
            jewellery (Image.Image): The image of the necklace to be overlaid.

        Returns:
            Image.Image: A PIL Image depicting the user wearing the specified necklace.
        """
        result = self.necklaceTryOnObject.necklaceTryOn(image = image, jewellery = jewellery)
        return result
    
    def clothingTryOn(self, image: Image.Image, jewellery: Image.Image) -> Image.Image:
        """
        Simulate wearing clothing on the user's image and generate the final output.

        Args:
            image (Image.Image): The user's image, ideally captured in a standing position.
            jewellery (Image.Image): The image of the clothing item to be overlaid.

        Returns:
            Image.Image: A PIL Image depicting the user wearing the specified clothing.
        """
        if image is None or jewellery is None:
            raise gr.Error("Choose a model photo and a necklace first.")
        if not self.clothingTryOnObject.loadModel():
            raise gr.Error(
                "The Stable Diffusion inpainting model could not be loaded, so outfit generation is "
                "unavailable. It needs access to the Hugging Face Hub (and a GPU for reasonable speed). "
                f"Details: {self.clothingTryOnObject.loadError}"
            )
        maskResult = self.clothingTryOnObject.getBinaryMask(image = image, jewellery = jewellery)
        if maskResult is None:
            raise gr.Error("Could not place the necklace: no person was detected in the photo.")
        tryOnOutput, mask = maskResult
        results = self.clothingTryOnObject.generateImage(image = tryOnOutput, mask = mask)
        if results is None:
            raise gr.Error("Outfit generation failed. See the server log for details.")
        return results