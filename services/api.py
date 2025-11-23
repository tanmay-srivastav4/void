from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import shutil
import os
from crew import SASESCrew
import json

app = FastAPI(title="SASES API")

sases_crew = SASESCrew()


@app.post("/api/v1/evaluate")
async def evaluate_answer_sheet(
    template: UploadFile = File(...),
    teacher_sheet: UploadFile = File(...),
    student_sheet: UploadFile = File(...)
):
    """
    Main endpoint to evaluate answer sheet by providing
    template, teacher's key, and the student's sheet.
    """
    
    temp_dir = "temp"
    os.makedirs(temp_dir, exist_ok=True)
    
    template_path = os.path.join(temp_dir, template.filename)
    teacher_path = os.path.join(temp_dir, teacher_sheet.filename) 
    student_path = os.path.join(temp_dir, student_sheet.filename)

    try:
        with open(template_path, "wb") as f:
            shutil.copyfileobj(template.file, f)
        
        with open(teacher_path, "wb") as f:
            shutil.copyfileobj(teacher_sheet.file, f)
            
        with open(student_path, "wb") as f:
            shutil.copyfileobj(student_sheet.file, f)
        
        
        print(f"Starting API pipeline for: {student_path}")
        result = sases_crew.process_answer_sheet(
            template_path=template_path,
            teacher_sheet_path=teacher_path,
            student_sheet_path=student_path
        )

        final_output = {}
        try:
            final_output = result.model_dump()
        except AttributeError:
            final_output = result

        return JSONResponse({
            "success": True,
            "result": final_output
        })
        
    except Exception as e:
        return JSONResponse({
            "success": False,
            "error": str(e)
        }, status_code=500)
    
    finally:
        if os.path.exists(template_path):
            os.remove(template_path)
        if os.path.exists(teacher_path):
            os.remove(teacher_path)
        if os.path.exists(student_path):
            os.remove(student_path)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app)