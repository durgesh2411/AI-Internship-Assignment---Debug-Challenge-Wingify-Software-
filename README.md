# Blood Test Analysis System

A comprehensive blood test analysis system built with CrewAI that provides professional medical insights, nutritional recommendations, and exercise planning based on blood test reports.

## Features

- **Medical Analysis**: Professional interpretation of blood test results by AI medical specialists
- **Nutritional Recommendations**: Evidence-based dietary advice based on laboratory findings
- **Exercise Planning**: Safe exercise prescriptions considering health markers
- **Report Verification**: Authentication and completeness validation of blood test reports
- **RESTful API**: FastAPI-based web service for easy integration

## Project Setup and Execution Guide

### Prerequisites

- Python 3.8 or higher
- OpenAI API key (for LLM functionality)
- Serper API key (optional, for web search capabilities)

### Installation

1. **Clone the repository**
   ```sh
   git clone <repository-url>
   cd blood-test-analyser-debug
   ```

2. **Install Required Libraries**
   ```sh
   pip install -r requirements.txt
   ```

3. **Set up Environment Variables**
   ```sh
   # Copy the example environment file
   cp .env.example .env

   # Edit .env file and add your API keys
   # OPENAI_API_KEY=your_openai_api_key_here
   # SERPER_API_KEY=your_serper_api_key_here
   ```

### Running the Application

1. **Start the FastAPI server**
   ```sh
   python main.py
   ```

2. **Access the API**
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/

### API Usage

#### Analyze Blood Test Report
- **Endpoint**: `POST /analyze`
- **Parameters**:
  - `file`: Blood test report PDF file
  - `query`: Optional query describing what analysis you need (default: "Summarise my Blood Test Report")

#### Example using curl:
```sh
curl -X POST "http://localhost:8000/analyze" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@blood_test_report.pdf" \
     -F "query=Analyze my cholesterol levels"
```

## System Architecture

### Agents
- **Doctor**: Senior medical professional for comprehensive blood test analysis
- **Verifier**: Medical report validator ensuring document authenticity
- **Nutritionist**: Clinical nutritionist providing dietary recommendations
- **Exercise Specialist**: Exercise physiologist creating safe workout plans

### Tasks
- **Medical Analysis**: Comprehensive interpretation of blood test results
- **Nutrition Analysis**: Dietary recommendations based on biomarkers
- **Exercise Planning**: Safe exercise prescriptions
- **Report Verification**: Document validation and completeness check

### Tools
- **BloodTestReportTool**: PDF reader for extracting blood test data
- **NutritionTool**: Analysis tool for nutrition-related biomarkers
- **ExerciseTool**: Planning tool for exercise recommendations
- **SerperSearchTool**: Web search for additional medical information

## File Structure

```
blood-test-analyser-debug/
├── agents.py          # AI agent definitions
├── main.py           # FastAPI application
├── task.py           # CrewAI task definitions
├── tools.py          # Custom tools for data processing
├── requirements.txt  # Python dependencies
├── .env.example     # Environment variables template
├── README.md        # Project documentation
├── data/            # Sample data and uploaded files
└── outputs/         # Generated analysis results
```

## Development Notes

- The system uses CrewAI framework for multi-agent collaboration
- All medical advice follows evidence-based practices
- Error handling and input validation are implemented throughout
- The system is designed for educational and informational purposes only

## Disclaimer

This system is for educational and informational purposes only. It should not replace professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare providers for medical decisions.
