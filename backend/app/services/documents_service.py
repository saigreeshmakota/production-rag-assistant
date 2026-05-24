import os


UPLOAD_FOLDER = "uploads"


def get_uploaded_documents():

    if not os.path.exists(
        UPLOAD_FOLDER
    ):

        return []

    return os.listdir(
        UPLOAD_FOLDER
    )


def delete_document(
    filename
):

    filepath = (
        f"{UPLOAD_FOLDER}/{filename}"
    )

    if os.path.exists(filepath):

        os.remove(filepath)

        return True

    return False