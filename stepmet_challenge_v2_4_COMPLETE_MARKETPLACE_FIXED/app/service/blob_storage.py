from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Any, Optional

from azure.storage.blob import BlobServiceClient


@dataclass(frozen=True)
class AzureBlobStore:
    """Tiny helper to read/write JSON blobs in Azure Storage.

    Requires AZURE_STORAGE_CONNECTION_STRING in environment.
    """
    connection_string: str
    container_name: str = "challenge-data"
    blob_name: str = "leaderboard.json"

    @classmethod
    def from_env(cls) -> "AzureBlobStore":
        cs = os.getenv("AZURE_STORAGE_CONNECTION_STRING", "").strip()
        if not cs:
            raise RuntimeError("AZURE_STORAGE_CONNECTION_STRING is not set.")
        container = os.getenv("CHALLENGE_STORAGE_CONTAINER", "challenge-data").strip() or "challenge-data"
        blob = os.getenv("CHALLENGE_STORAGE_BLOB", "leaderboard.json").strip() or "leaderboard.json"
        return cls(connection_string=cs, container_name=container, blob_name=blob)

    def _client(self) -> BlobServiceClient:
        return BlobServiceClient.from_connection_string(self.connection_string)

    def ensure_container(self) -> None:
        service = self._client()
        container = service.get_container_client(self.container_name)
        try:
            container.create_container()
        except Exception:
            # container exists or race
            pass

    def read_json(self) -> Optional[dict[str, Any]]:
        service = self._client()
        blob = service.get_blob_client(container=self.container_name, blob=self.blob_name)
        try:
            data = blob.download_blob().readall()
        except Exception:
            return None
        try:
            return json.loads(data.decode("utf-8"))
        except Exception:
            return None

    def write_json(self, payload: dict[str, Any]) -> None:
        self.ensure_container()
        service = self._client()
        blob = service.get_blob_client(container=self.container_name, blob=self.blob_name)
        data = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
        blob.upload_blob(data, overwrite=True, content_type="application/json")
