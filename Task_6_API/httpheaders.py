from enum import Enum


class HttpHeaders(Enum):
    HTTP_100 = "100 Continue"
    HTTP_203 = "203 Non-Authoritative Information"
    HTTP_302 = "302 Found"
    HTTP_401 = "401 Unauthorized"
    HTTP_404 = "404 Not Found"
    HTTP_502 = "502 Bad Gateway"
