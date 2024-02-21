import requests
from typing import Dict, Any, Optional, Union

class APIClient:
    """
    Simple API client for dynamically invoking REST APIs and passing data between chained requests.
    """
    def __init__(self, base_url: Optional[str] = None, headers: Optional[Dict[str, str]] = None):
        self.base_url = base_url or ''
        self.headers = headers or {}

    def request(self, method: str, endpoint: str, params: Optional[Dict[str, Any]] = None,
                data: Optional[Union[Dict[str, Any], str]] = None, headers: Optional[Dict[str, str]] = None) -> Any:
        url = self.base_url + endpoint
        combined_headers = {**self.headers, **(headers or {})}
        response = requests.request(method, url, params=params, json=data if isinstance(data, dict) else None, data=data if isinstance(data, str) else None, headers=combined_headers)
        response.raise_for_status()
        try:
            return response.json()
        except Exception:
            return response.text

    def chain(self, chain_instructions: list) -> list:
        """
        Perform multiple chained API requests based on instructions, passing results downstream.
        chain_instructions: list of dicts [{'method', 'endpoint', 'params', 'data', ...}]
        """
        results = []
        prev_result = None
        for instr in chain_instructions:
            params = instr.get('params')
            data = instr.get('data')
            # Allow passing previous result as data/params
            if instr.get('use_prev_as') == 'data' and prev_result:
                data = prev_result
            if instr.get('use_prev_as') == 'params' and prev_result:
                params = prev_result
            result = self.request(
                instr['method'], instr['endpoint'], params=params, data=data, headers=instr.get('headers')
            )
            results.append(result)
            prev_result = result
        return results
