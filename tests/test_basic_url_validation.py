import pytest
from pydantic import ValidationError
from app.schemas import UrlValidator

def test_correct_url():
    result = UrlValidator(url="https://github.com/psf/requests")
    assert result.url == "https://github.com/psf/requests"

def test_non_github_correct_urls():
    with pytest.raises(ValidationError):
        UrlValidator(url="https://google.com/psf/requests")

def test_rejects_url_without_repo():
    with pytest.raises(ValidationError):
        UrlValidator(url="https://github.com/psf")

def test_accepts_trailing_slash():
    result = UrlValidator(url="https://github.com/psf/requests/")
    assert result.url == "https://github.com/psf/requests/"