import logging
import uuid
import httpx

logger = logging.getLogger("api_client")


class BaseAPIClient:
    """Reusable HTTP facade providing pooling, retries, tracing IDs, and logging."""

    def __init__(
        self,
        base_url: str,
        token: str | None = None,
        timeout: float = 15.0,
        max_retries: int = 2,
    ) -> None:
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        if token:
            headers["Cookie"] = f"token={token}"

        transport = httpx.HTTPTransport(retries=max_retries)
        self._client = httpx.Client(
            base_url=base_url.rstrip("/"),
            headers=headers,
            timeout=timeout,
            transport=transport,
        )

    def _request(self, method: str, endpoint: str, **kwargs) -> httpx.Response:
        request_id = str(uuid.uuid4())
        headers = kwargs.pop("headers", {})
        headers["X-Request-ID"] = request_id

        response = self._client.request(method, endpoint, headers=headers, **kwargs)
        elapsed_ms = response.elapsed.total_seconds() * 1000

        logger.info(
            "%s %s -> %s (%.1f ms) [req_id=%s]",
            method,
            endpoint,
            response.status_code,
            elapsed_ms,
            request_id,
        )
        return response

    def get(self, endpoint: str, **kwargs) -> httpx.Response:
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs) -> httpx.Response:
        return self._request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs) -> httpx.Response:
        return self._request("PUT", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs) -> httpx.Response:
        return self._request("DELETE", endpoint, **kwargs)

    def close(self) -> None:
        self._client.close()