import os
import json
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)

deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")


def diagnose(metrics):

    prompt = f"""
System metrics show abnormal behaviour.

Latency: {metrics["latency_ms"]}
Error rate: {metrics["error_rate"]}
CPU: {metrics["cpu"]}

Provide:
1. Root cause
2. Immediate fix
3. Long term fix
Return JSON.
"""

    response = client.responses.create(
        model=deployment,
        input=prompt
    )

    text = response.output_text

    try:
        return json.loads(text)
    except:
        return {"analysis": text}