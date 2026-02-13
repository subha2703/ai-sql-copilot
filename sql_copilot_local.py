from langchain.llms import CTransformers
from langchain.chains import SQLDatabaseChain
from langchain.utilities import SQLDatabase
from langchain.prompts.prompt import PromptTemplate
from fpdf import FPDF
import sqlite3

# === 1. Connect to your SQLite database ===
db = SQLDatabase.from_uri("sqlite:///sales.db")

# === 2. Load the TinyLLaMA model ===
llm = CTransformers(
    model="models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf",
    model_type="llama",
    config={"max_new_tokens": 256, "temperature": 0.5}
)

# === 3. Prompt template ===
DEFAULT_PROMPT = PromptTemplate(
    input_variables=["question"],
    template="""
You are an AI data analyst.
Given an input question, convert it to a SQL query.
Return ONLY the SQL query.

Question: {question}
SQL Query:
""")

# === 4. Setup the SQL Chain ===
db_chain = SQLDatabaseChain.from_llm(llm, db, verbose=True, prompt=DEFAULT_PROMPT)

# === 5. Ask your question ===
question = input("Enter your question: ")
response = db_chain.run(question)

# === 6. Execute SQL manually to get result ===
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()
try:
    cursor.execute(response)
    result = cursor.fetchall()
except Exception as e:
    result = f"SQL Error: {e}"
conn.close()

# === 7. Print and save output ===
print("\nQuestion:", question)
print("Generated SQL:", response)
print("Result:", result)

# Save to TXT
with open("query_result.txt", "w") as f:
    f.write(f"Question: {question}\n")
    f.write(f"SQL: {response}\n")
    f.write(f"Result: {result}\n")

# Save to PDF
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.multi_cell(0, 10, f"Question: {question}\n\nSQL: {response}\n\nResult: {result}")
pdf.output("query_result.pdf")

print("✅ Saved to query_result.txt and query_result.pdf")
