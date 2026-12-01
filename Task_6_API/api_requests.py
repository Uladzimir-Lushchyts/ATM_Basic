import requests


REQUEST_TIMEOUT = (10, 30)


def get_by_url(url):
    try:
        return requests.get(url, timeout=REQUEST_TIMEOUT)
    except requests.exceptions.Timeout as e:
        raise AssertionError(
            f"Timeout error when getting url: '{url}'") from e
    except requests.exceptions.ConnectionError as e:
        raise AssertionError(
            f"Connection error when getting url: '{url}'") from e
    except requests.exceptions.RequestException as e:
        raise AssertionError(
            f"Error when getting url: '{url}'. Details: {e}") from e
