from langchain_community.utilities import SQLDatabase
from langchain_openai import AzureChatOpenAI
from langchain.agents import create_sql_agent
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain.agents.agent_types import AgentType


# Azure OpenAI Configuration
endpoint = "https://703397288-3374-resource.cognitiveservices.azure.com/"
api_key = "WDrjJfE5VZtoxwfXpOxmzolGvNyE20TLdUzfePknH5D2t4aRJchWJQQJ99BLACHYHv6XJ3w3AAAAACOG0Ghe"
deployment_name = "gpt-4.1-nano"
api_version = "2024-02-15-preview"

# Create database connection
db = SQLDatabase.from_uri("sqlite:///./invoice_data.db")

# check that the database has been instantiated correctly
db.get_usable_table_names()

# Initialize Azure OpenAI LLM
llm = AzureChatOpenAI(
    deployment_name=deployment_name,
    model_name=deployment_name,
    openai_api_base=endpoint,
    openai_api_key=api_key,
    openai_api_version=api_version,
    temperature=0,
    verbose=True
)


agent_executor = create_sql_agent(
    llm=llm,
    toolkit=SQLDatabaseToolkit(db=db, llm=llm),
    verbose=True,
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
)

agent_executor.run(
    "How many employees are there?"
)
