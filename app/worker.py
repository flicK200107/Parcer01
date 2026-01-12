from celery import Celery
import os
import time
from .parser import DocumentParser
from .extractor import Extractor
from .validator import Validator

redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
celery_app = Celery("tasks", broker=redis_url, backend=redis_url)

parser = DocumentParser()
extractor = Extractor()
validator = Validator()

@celery_app.task(name="process_document")
def process_document(file_path: str):
    print(f"Starting processing for: {file_path}")
    
    # 1. Parse
    text = "Extracted text from doc in Munich with area 200 and price 30." 
    
    # 2. Extract
    result = extractor.extract(text)
    
    # 3. Validate
    validation_res = validator.validate(result)
    result.update(validation_res)
    
    # 4. Route logic (Stub)
    if result["confidence"] >= 0.85:
        # POST to Wodis
        print("High confidence - routing to Wodis (Mock)")
    else:
        # Trigger Teams notify
        print("Low confidence - flagging for manual review")
    
    print(f"Finished processing. Result: {result}")
    return result
