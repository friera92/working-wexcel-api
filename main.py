from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

import pandas as pd

origins = [
    "http://localhost:5173",  # Vue
    "http://127.0.0.1:8080",
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "API funcionando"}

@app.post("/upload-excel/")
async def upload_excel(file: UploadFile = File(...)):
    # Aquí por ahora solo devolvemos información básica del archivo
    sheets_info = getsheets_(file.file)
    return JSONResponse({
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(await file.read()),
        "sheets_info": sheets_info
    })

def getsheets(file):
    df = pd.read_excel(file, sheet_name=None)
    # Crear un dict con nombre de hoja y columnas
    sheets_info = {}
    for sheet_name, data in df.items():
        sheets_info[sheet_name] = list(data.columns)
    return sheets_info

def getsheets_(file):
    all_sheets = pd.read_excel(file, sheet_name=None, header=None)

    sheets_info = {}

    for sheet_name, df in all_sheets.items():
        preview = df.head(10).fillna("").values.tolist()

        sheets_info[sheet_name] = {
            "preview": preview,
            "total_rows": len(df),
            "total_columns": len(df.columns)
        }

    return sheets_info