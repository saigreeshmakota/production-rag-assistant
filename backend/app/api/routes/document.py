from typing import List

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends
)

import aiofiles

from app.core.security import (
    get_current_user
)

from app.utils.chunking import (
    chunk_text
)

from app.services.document_service import (
    extract_text_from_pdf
)

from app.services.vector_service import (
    store_embeddings
)

from app.services.documents_service import (
    delete_document
)

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

# ---------------- USER DOCUMENT STORAGE ---------------- #

user_documents = {}

# ---------------- UPLOAD DOCUMENTS ---------------- #

@router.post("/upload")
async def upload_documents(
    files: List[UploadFile] = File(...),
    current_user: dict = Depends(get_current_user)
):

    uploaded_files = []

    user_email = current_user["email"]

    if user_email not in user_documents:

        user_documents[user_email] = []

    for file in files:

        filepath = f"uploads/{file.filename}"

        async with aiofiles.open(
            filepath,
            "wb"
        ) as out_file:

            content = await file.read()

            await out_file.write(content)

        text = extract_text_from_pdf(
            filepath
        )

        chunks = chunk_text(
            text
        )

        store_embeddings(
            chunks,
            file.filename,
            user_email
        )

        # ---------- SAVE USER OWNERSHIP ---------- #

        if file.filename not in user_documents[user_email]:

            user_documents[user_email].append(
                file.filename
            )

        print(f"\n===== {file.filename} =====")

        print(f"Total chunks: {len(chunks)}")

        uploaded_files.append(
            file.filename
        )

    return {
        "message": "Files uploaded successfully",
        "files": uploaded_files
    }

# ---------------- GET DOCUMENTS ---------------- #

@router.get("/")
async def list_documents(
    current_user = Depends(get_current_user)
):

    user_email = current_user["email"]

    documents = user_documents.get(
        user_email,
        []
    )

    return {
        "documents": documents
    }

# ---------------- DELETE DOCUMENT ---------------- #

@router.delete("/delete/{filename:path}/")
async def remove_document(
    filename: str,
    current_user = Depends(get_current_user)
):

    user_email = current_user["email"]

    deleted = delete_document(
        filename
    )

    # ---------- REMOVE FROM MEMORY ---------- #

    if deleted:

        if user_email in user_documents:

            if filename in user_documents[user_email]:

                user_documents[user_email].remove(
                    filename
                )

        return {
            "message": "Document deleted successfully"
        }

    return {
        "message": "Document not found"
    }