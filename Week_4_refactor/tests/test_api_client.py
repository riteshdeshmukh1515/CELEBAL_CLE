import json
from unittest.mock import MagicMock, patch

import pytest
import requests

from taxi_pipeline.api_client import ApiError, fetch_json, save_json


def _response(status=200, payload=None):
    resp = MagicMock()
    resp.status_code = status
    resp.json.return_value = payload or {}
    if status >= 400:
        resp.raise_for_status.side_effect = requests.HTTPError(f"HTTP {status}", response=resp)
    return resp


@patch("taxi_pipeline.api_client.time.sleep")
@patch("taxi_pipeline.api_client.requests.get")
def test_fetch_json_retries_then_succeeds(mock_get, _sleep):
    mock_get.side_effect = [requests.ConnectionError("boom"), _response(200, {"ok": True})]
    assert fetch_json("http://x", retries=3) == {"ok": True}
    assert mock_get.call_count == 2


@patch("taxi_pipeline.api_client.time.sleep")
@patch("taxi_pipeline.api_client.requests.get")
def test_fetch_json_gives_up_after_retries(mock_get, _sleep):
    mock_get.return_value = _response(503)
    with pytest.raises(ApiError):
        fetch_json("http://x", retries=2)
    assert mock_get.call_count == 2


@patch("taxi_pipeline.api_client.requests.get")
def test_fetch_json_does_not_retry_client_errors(mock_get):
    mock_get.return_value = _response(404)
    with pytest.raises(ApiError):
        fetch_json("http://x", retries=3)
    assert mock_get.call_count == 1


def test_save_json_roundtrip(tmp_path):
    path = save_json({"a": 1}, tmp_path / "deep" / "f.json")
    assert json.loads(path.read_text()) == {"a": 1}
