from api_requests import get_by_url
from api_tests import (test_status_code_200,
                       test_content_type_text_html,
                       test_h1_header,
                       test_status_code_404,
                       test_content_type_image_jpeg)
from httpheaders import HttpHeaders


group_1xx_url = 'https://http.cat/status/100'
group_2xx_url = 'https://http.cat/status/203'
group_3xx_url = 'https://http.cat/status/302'
group_4xx_url = 'https://http.cat/status/401'
group_5xx_url = 'https://http.cat/status/502'
status_page_url = 'https://http.cat/status/'


def main():
    # Group 1xx tests
    response_1xx = get_by_url(group_1xx_url)
    test_page_response(response_1xx, HttpHeaders.HTTP_100.value)

    # Group 2xx tests
    response_2xx = get_by_url(group_2xx_url)
    test_page_response(response_2xx, HttpHeaders.HTTP_203.value)

    # Group 3xx tests
    response_3xx = get_by_url(group_3xx_url)
    test_page_response(response_3xx, HttpHeaders.HTTP_302.value)

    # Group 4xx tests
    response_4xx = get_by_url(group_4xx_url)
    test_page_response(response_4xx, HttpHeaders.HTTP_401.value)

    # Group 5xx tests
    response_5xx = get_by_url(group_5xx_url)
    test_page_response(response_5xx, HttpHeaders.HTTP_502.value)

    # 'Status' endpoint test
    response_404 = get_by_url(status_page_url)
    test_status_code_404(response_404)
    test_content_type_image_jpeg(response_404)


def test_page_response(response, http_header_text):
    """
    Tests a page that:
    - returns 200 status code
    - has content-type: text/html
    - text header in <main> -> <h1>
    """

    test_status_code_200(response)
    test_content_type_text_html(response)
    test_h1_header(response, http_header_text)


if __name__ == '__main__':
    main()
