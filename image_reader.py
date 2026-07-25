from PIL import Image
from ai import model


def analyze_image(uploaded_file):

    try:

        image = Image.open(uploaded_file)

        response = model.generate_content([
            "Describe this image in detail.",
            image
        ])

        return response.text

    except Exception as e:

        return f"❌ Image Error: {e}"