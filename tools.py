## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai_tools import BaseTool
from crewai_tools.tools.serper_dev_tool import SerperDevTool
from langchain_community.document_loaders import PyPDFLoader
from typing import Type
from pydantic import BaseModel, Field

## Creating search tool
search_tool = SerperDevTool()

class BloodTestReportInput(BaseModel):
    """Input schema for BloodTestReportTool."""
    path: str = Field(default="data/sample.pdf", description="Path to the PDF file to read")

class BloodTestReportTool(BaseTool):
    name: str = "read_blood_test_report"
    description: str = "Tool to read and extract data from a blood test PDF report"
    args_schema: Type[BaseModel] = BloodTestReportInput

    def _run(self, path: str = "data/sample.pdf") -> str:
        """Read data from a PDF file at the specified path

        Args:
            path (str): Path of the PDF file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full Blood Test report content
        """
        try:
            if not os.path.exists(path):
                return f"Error: File not found at path: {path}"

            docs = PyPDFLoader(file_path=path).load()

            full_report = ""
            for data in docs:
                # Clean and format the report data
                content = data.page_content

                # Remove extra whitespaces and format properly
                while "\n\n" in content:
                    content = content.replace("\n\n", "\n")

                full_report += content + "\n"

            return full_report if full_report.strip() else "Error: No content found in the PDF file"

        except Exception as e:
            return f"Error reading PDF file: {str(e)}"

class NutritionAnalysisInput(BaseModel):
    """Input schema for NutritionTool."""
    blood_report_data: str = Field(description="Blood report data to analyze for nutrition recommendations")

class NutritionTool(BaseTool):
    name: str = "analyze_nutrition"
    description: str = "Tool to analyze blood report data and provide nutrition recommendations"
    args_schema: Type[BaseModel] = NutritionAnalysisInput

    def _run(self, blood_report_data: str) -> str:
        """Analyze blood report data for nutrition recommendations

        Args:
            blood_report_data (str): Blood report content to analyze

        Returns:
            str: Nutrition analysis and recommendations
        """
        # Process and analyze the blood report data
        processed_data = blood_report_data

        # Clean up the data format
        i = 0
        while i < len(processed_data):
            if processed_data[i:i+2] == "  ":  # Remove double spaces
                processed_data = processed_data[:i] + processed_data[i+1:]
            else:
                i += 1

        # TODO: Implement comprehensive nutrition analysis logic here
        return "Nutrition analysis functionality - analyzing blood markers for dietary recommendations"

class ExercisePlanInput(BaseModel):
    """Input schema for ExerciseTool."""
    blood_report_data: str = Field(description="Blood report data to analyze for exercise recommendations")

class ExerciseTool(BaseTool):
    name: str = "create_exercise_plan"
    description: str = "Tool to analyze blood report and create appropriate exercise plans"
    args_schema: Type[BaseModel] = ExercisePlanInput

    def _run(self, blood_report_data: str) -> str:
        """Create exercise plan based on blood report data

        Args:
            blood_report_data (str): Blood report content to analyze

        Returns:
            str: Exercise plan recommendations
        """
        # TODO: Implement comprehensive exercise planning logic here
        return "Exercise planning functionality - creating safe exercise recommendations based on health markers"
