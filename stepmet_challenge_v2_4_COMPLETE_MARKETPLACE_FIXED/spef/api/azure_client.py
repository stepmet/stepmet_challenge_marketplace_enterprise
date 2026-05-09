import os
from typing import List, Dict, Optional

from openai import AzureOpenAI


def _get_client() -> AzureOpenAI:
    """Create an Azure OpenAI client using environment variables.

    Required:
      - AZURE_OPENAI_ENDPOINT (e.g. https://<resource>.openai.azure.com)
      - AZURE_OPENAI_KEY
    Optional:
      - AZURE_OPENAI_API_VERSION (default: 2024-06-01)
    """
    endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT")
    key = os.environ.get("AZURE_OPENAI_KEY")
    api_version = os.environ.get("AZURE_OPENAI_API_VERSION", "2024-06-01")

    if not endpoint or not key:
        raise RuntimeError("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_KEY must be set.")

    return AzureOpenAI(
        api_key=key,
        azure_endpoint=endpoint,
        api_version=api_version,
    )


def run_chat_completion(
    messages: List[Dict[str, str]],
    deployment: Optional[str] = None,
    temperature: float = 0.2,
    max_tokens: int = 2000,
) -> str:
    """Run a chat completion on Azure OpenAI and return the assistant content.

    Note: `deployment` must be the Azure OpenAI *deployment name*.
    If not provided, the function reads AZURE_OPENAI_DEPLOYMENT.
    """
    deployment = deployment or os.environ.get("AZURE_OPENAI_DEPLOYMENT")
    if not deployment:
        raise RuntimeError("No deployment name provided and AZURE_OPENAI_DEPLOYMENT not set.")

    client = _get_client()

    resp = client.chat.completions.create(
        model=deployment,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )

    # take first choice safely
    if not resp.choices:
        return ""
    msg = resp.choices[0].message
    return (msg.content or "").strip()
