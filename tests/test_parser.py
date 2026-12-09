# tests/test_parser.py
from unittest.mock import Mock, patch

from day3_pipeline import parser


def test_fetch_users_uses_mock_http():
    response = Mock()
    response.json.return_value = [{"id": 1, "name": "Ada"}]

    with patch.object(parser.requests, "get", return_value=response) as get_mock:
        users = parser.fetch_users("https://example.test/users")

        get_mock.assert_called_once_with("https://example.test/users", timeout=10)
        response.raise_for_status.assert_called_once()
        assert users == [{"id": 1, "name": "Ada"}]
