from bs4 import BeautifulSoup


def test_status_code_200(response):
    status_code = response.status_code
    assert status_code == 200, \
        f"Request status code is '{status_code}' while expected 200"


def test_status_code_404(response):
    status_code = response.status_code
    assert status_code == 404, \
        f"Request status code is '{status_code}' while expected 404"


def test_content_type_text_html(response):
    content_type = response.headers['content-type']
    assert content_type.startswith("text/html"), \
        f"Request content-type is '{content_type}' while expected 'text/html'"


def test_content_type_image_jpeg(response):
    content_type = response.headers['content-type']
    assert content_type.startswith("image/jpeg"), \
        f"Request content-type is '{content_type}' while expected 'image/jpeg'"


def test_h1_header(response, expected_h1_text):
    beautiful_soup = BeautifulSoup(response.text, 'html.parser')
    main = beautiful_soup.find('main')
    assert main is not None, "No main tag found on the page"
    h1 = main.find('h1')
    assert h1 is not None, "Requested h1 value is not found on the page"
    assert h1.text == expected_h1_text, \
        f"Request h1 text is '{h1.text}' while expected '{expected_h1_text}'"
