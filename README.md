# SQL Query Generator with GenAI

This project leverages Google's Gemini AI to transform natural language into SQL queries, making database interactions more accessible to non-technical users. Follow the steps below to set up the development environment.

## Technology Stack

### Gemini AI
Gemini is Google's powerful multimodal AI model that excels at understanding and generating human-like text, code, and more. In this project, we utilize Gemini's natural language understanding capabilities to:
- Interpret user queries in plain English
- Generate accurate and efficient SQL queries
- Provide explanations for the generated queries
- Handle various SQL dialects and database schemas

### Streamlit
Streamlit is an open-source Python library that makes it easy to create and share beautiful, custom web apps for machine learning and data science. In this project, Streamlit powers our interactive web interface with these features:

- **Rapid Development**: Quickly build interactive UIs with minimal code
- **Real-time Updates**: See query results update instantly as you type
- **Built-in Components**: Utilize pre-built widgets for inputs, tables, and visualizations
- **No Frontend Required**: Create web interfaces using only Python
- **Interactive Elements**: Sliders, buttons, and text inputs for dynamic query building

### SQLite
SQLite is a C-language library that implements a small, fast, self-contained, high-reliability, full-featured SQL database engine. In this project, we use SQLite because:

- **Serverless Architecture**: No separate server process needed
- **Zero Configuration**: No setup or administration required
- **Single Database File**: All data stored in a single file (retail.db)
- **Transaction Support**: ACID-compliant transactions
- **Cross-Platform**: Works across different operating systems

The combination of Gemini's AI capabilities with Streamlit's intuitive interface and SQLite's lightweight database creates a powerful tool that makes database querying accessible to users of all technical levels.

## Project Flow

1. **User Input**
   - User provides a natural language query (e.g., "Show me all customers who made purchases above $1000 last month")

2. **Query Processing**
   - The application sends the query to Gemini AI
   - Gemini analyzes the intent and context of the request
   - The system identifies the required tables and relationships

3. **SQL Generation**
   - Gemini generates the appropriate SQL query
   - The query is validated for syntax and safety
   - Query optimization is performed if necessary

4. **Execution & Results**
   - The validated SQL query is executed against the database
   - Results are fetched and formatted for readability
   - The system provides the SQL query used for transparency

5. **Feedback Loop**
   - Users can refine their queries based on results
   - The system learns from feedback to improve future queries

## Key Features

- **Natural Language to SQL**: Convert plain English to complex SQL queries
- **Multi-database Support**: Works with various SQL databases
- **Query Explanation**: Understand how your natural language translates to SQL
- **Safe Execution**: Built-in validation to prevent harmful queries
- **Interactive Interface**: Easy-to-use interface for both technical and non-technical users


## Getting Started

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)
- Google Gemini API key (Get it from [Google AI Studio](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/Generate-sql-query-using-genAI.git
   cd Generate-sql-query-using-genAI
   ```

2. **Set up a virtual environment**:
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   - Create a `.env` file in the root directory
   - Add your Gemini API key:
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```
### Running the Application

1. **Start the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

2. **Access the web interface**:
   - Open your browser and go to `http://localhost:8501`
   - Enter your natural language query in the input box
   - View the generated SQL and results

### Example Queries
- "Show me the top 10 customers by total purchases"
- "List all products with stock quantity less than 20"
- "What were the total sales last month?"

### Troubleshooting
- If you get API key errors, ensure your `.env` file is correctly set up
- Make sure all dependencies are installed from `requirements.txt`
- Check that your database is properly connected and contains the expected tables

## Setting Up the Virtual Environment

### Windows
1. Open Command Prompt or PowerShell
2. Navigate to the project directory:
   ```
   cd path\to\project\directory
   ```
3. Create a virtual environment:
   ```
   python -m venv venv
   ```
4. Activate the virtual environment:
   ```
   .\venv\Scripts\activate
   ```

### macOS/Linux
1. Open Terminal
2. Navigate to the project directory:
   ```
   cd /path/to/project/directory
   ```
3. Create a virtual environment:
   ```
   python3 -m venv venv
   ```
4. Activate the virtual environment:
   ```
   source venv/bin/activate
   ```

## Installing Dependencies

1. With the virtual environment activated, install the required packages:
   ```
   pip install -r requirements.txt
   ```

2. Verify the installation by checking the installed packages:
   ```
   pip list
   ```

## Deactivating the Virtual Environment

When you're done working on the project, you can deactivate the virtual environment by running:
```
deactivate
```

## Notes
- Always activate the virtual environment before working on the project
- The `venv` directory is in `.gitignore` by default, so it won't be committed to version control
- To install new packages, use `pip install package_name` and then update requirements.txt with `pip freeze > requirements.txt`
