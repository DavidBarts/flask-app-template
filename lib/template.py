import os, os.path

from flask import request, session, g, current_app
from jinja2 import Environment, FileSystemLoader, select_autoescape
from typing import Any

_ROUTE_SEP = "/"
_EXTEN = ".html"
_INDEX = "index" + _EXTEN

def render_template(**context: Any) -> str:
    template_path = request.path[1:]
    if template_path.endswith(_ROUTE_SEP):
        template_path += _INDEX
    context.setdefault('request', request)
    context.setdefault('session', session)
    context.setdefault('g', g)
    context.setdefault('config', current_app.config)
    return get_engine().get_template(template_path).render(**context)

def get_engine():
    if not hasattr(g, 'jenv'):
        g.jenv = Environment(loader=FileSystemLoader(['routes', 'templates']), autoescape=select_autoescape())
    return g.jenv
