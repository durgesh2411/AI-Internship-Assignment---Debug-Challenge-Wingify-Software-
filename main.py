from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Query
from fastapi.responses import JSONResponse
import os
import uuid
import asyncio
import time
from datetime import datetime
from typing import Optional, List

from crewai import Crew, Process
from agents import doctor, verifier, nutritionist, exercise_specialist
from task import help_patients, nutrition_analysis, exercise_planning, verification

# database import
from database import db

app = FastAPI(title="Blood Test Report Analyser with Simple Database")

def run_crew(query: str, file_path: str="data/sample.pdf"):
    """To run the whole crew"""
    medical_crew = Crew(
        agents=[verifier, doctor, nutritionist, exercise_specialist],
        tasks=[verification, help_patients, nutrition_analysis, exercise_planning],
        process=Process.sequential,
        verbose=True
    )

    result = medical_crew.kickoff({'query': query, 'file_path': file_path})
    return result

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Blood Test Report Analyser API is running"}

@app.post("/analyze")
async def analyze_blood_report(
    file: UploadFile = File(...),
    query: str = Form(default="Summarise my Blood Test Report")
):
    """Analyze blood test report and save results to simple database"""

    # Generate unique filename to avoid conflicts
    file_id = str(uuid.uuid4())
    file_path = f"data/blood_test_report_{file_id}.pdf"

    # Track processing time
    start_time = time.time()

    try:
        # Ensure data directory exists
        os.makedirs("data", exist_ok=True)

        # Read and save uploaded file
        file_content = await file.read()
        with open(file_path, "wb") as f:
            f.write(file_content)

        # Validate query
        if query == "" or query is None:
            query = "Summarise my Blood Test Report"

        # Process the blood report with all specialists
        response = run_crew(query=query.strip(), file_path=file_path)

        # Calculate processing time
        processing_time = time.time() - start_time

        # Save to simple database
        analysis_id = db.save_analysis(
            filename=file.filename,
            query=query,
            analysis_result=str(response),
            processing_time=processing_time
        )

        return {
            "status": "success",
            "analysis_id": analysis_id,
            "query": query,
            "analysis": str(response),
            "file_processed": file.filename,
            "processing_time": round(processing_time, 2)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing blood report: {str(e)}")

    finally:
        # Clean up uploaded file
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass  # Ignore cleanup errors


# Simple database endpoints

@app.get("/analysis/{analysis_id}")
async def get_analysis(analysis_id: int):
    """Get a specific analysis by ID"""
    analysis = db.get_analysis(analysis_id)

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    return analysis


@app.get("/analyses")
async def get_recent_analyses(limit: int = Query(10, ge=1, le=100)):
    """Get recent analyses"""
    analyses = db.get_recent_analyses(limit)
    return {"analyses": analyses, "limit": limit}


@app.get("/stats")
async def get_system_stats():
    """Get simple system statistics"""
    stats = db.get_stats()
    return {"stats": stats, "timestamp": datetime.now().isoformat()}


@app.get("/search")
async def search_analyses(
    q: str = Query(..., min_length=3),
    limit: int = Query(10, ge=1, le=50)
):
    """Search analyses by filename or query"""
    results = db.search_analyses(q, limit)
    return {"query": q, "results": results, "total_results": len(results)}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
