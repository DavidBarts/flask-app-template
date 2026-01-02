import html
from flask import request
from lib.template import render_template
import pprint

def get() -> str:
    request_dump = pprint.pformat(request.__dict__)
    return render_template(**locals())
