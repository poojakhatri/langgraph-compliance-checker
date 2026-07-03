from app.graph.compliance_graph import graph
from dotenv import load_dotenv
load_dotenv()
result = graph.invoke(

{}

)

print(

result["result"]

)
