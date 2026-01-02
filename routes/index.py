import html
from flask import request
import pprint

def get() -> str:
    return (
        "<!DOCTYPE html>\n"
        "<html>\n"
        "  <head>\n"
        '    <meta charset="utf-8" />\n'
        '    <title>Hello</title>\n'
        "  </head>\n"
        "  <body>\n"
        "    <h1>Hello</h1>\n"
        "    <p>Hello, world!</p>\n"
        "    <h2>Request Data Dump</h2>\n"
        "      <pre>" + html.escape(pprint.pformat(request.__dict__)) + "</pre>\n"
        "  </body>\n"
        "</html>\n"
    )
