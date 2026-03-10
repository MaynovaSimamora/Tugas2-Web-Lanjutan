from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import SessionLocal, engine

# Membuat semua tabel di database
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Tugas 2 Pemrograman Web Lanjutan Maynova")

# Fungsi get_db 
def get_db():
    db = SessionLocal()
    try:
        yield db # Menyisipkan sesi ke dalam route FastAPI 
    finally:
        db.close() # Menutup sesi otomatis setelah request selesai 

# Endpoint Tambahan untuk Mengisi Data 
@app.post("/items/", response_model=schemas.ItemResponse)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = models.Item(name=item.name, description=item.description)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# Implementasikan endpoint GET /items/ 
@app.get("/items/", response_model=list[schemas.ItemResponse])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = db.query(models.Item).offset(skip).limit(limit).all()
    return items

# Implementasikan endpoint GET /items/{id} 
@app.get("/items/{id}", response_model=schemas.ItemResponse)
def read_item(id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item