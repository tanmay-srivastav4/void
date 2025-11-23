# main.py
import json
from dotenv import load_dotenv

load_dotenv() 

from crew import SASESCrew

def run_full_pipeline():
    """
    Initializes and runs the complete SASESCrew pipeline.
    """
    
    print("Initializing SASESCrew with all agents...")
    crew = SASESCrew()
    
    TEMPLATE_PATH = "data/template.jpg"
    TEACHER_SHEET_PATH = "data/teacher_key_sheet.jpg"
    STUDENT_SHEET_PATH = "data/student_sheet_001.jpg"
    
    print(f"Starting full pipeline for: {STUDENT_SHEET_PATH}")
    
    result = crew.process_answer_sheet(
        template_path=TEMPLATE_PATH,
        teacher_sheet_path=TEACHER_SHEET_PATH,
        student_sheet_path=STUDENT_SHEET_PATH
    )
    
    print("\n--- Full Pipeline Complete ---")
    print("Final Result:")
    
    try:
        print(json.dumps(result.model_dump(), indent=2))
    except AttributeError:
        print(result)

if __name__ == "__main__":
    run_full_pipeline()