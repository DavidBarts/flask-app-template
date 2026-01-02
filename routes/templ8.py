from flask import request, render_template

def get():
    return render_template(request.path[1:])
