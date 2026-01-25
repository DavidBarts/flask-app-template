Introduction
------------

This is what I have come up with (so far) as scaffolding for a Flask-based
web application I am creating. Of particular note is the ``appgen`` script, which
implements simple file-based routing for Flask. It does so by examining the
``routes`` subdirectory (actually a Python module), and the files therein,
and then creating an ``app.py`` file that will launch Flask on those routes.

(Yes, I know there is at least one other project doing such a thing. I didn't
like how it worked and I found its code to be fragile. It was easier to crank
out something from scratch than to modify that code.)

See ``appgen.rst`` for more information on that script.

The ``routes`` Directory
------------------------

These files both define the routes we serve and tell how to serve them.

It should be a regular directory tree of Python (``*.py``) and templated
HTML (``*.html``) files. It needs to be structured as a Python module
(with ``__init__.py`` files), but don't worry about this, appgen makes
those itself. (They should be empty, so as not to confuse the importer
during the route generation process.)

The Files in ``routes``
-----------------------

There are basically two sorts, Python source code (*.py), and Jinja templates
(*.html). The two are related by name; e.g. ``foo.html`` will contain the
templated HTML rendered by ``foo.py``. The Python source files can contain any
code needed to implement the services at that route. The one convention is that
there must be a top-level function for each HTTP request method supported (e.g.
you must create a ``get`` function in order for a GET request to be implemented
at that route).

As for web servers since the dawn of the Web, the name ``index`` is special in
that it defines both a route ending in ``index.html`` and a route on the path
of the directory in which it resides.

There is no provision for the special Flask routes with variable values to
capture in angle brackets, for the simple reason that I, personally, prefer to
use query strings to represent such request arguments. It should be not a whole
lot of extra work to add them in should one desire them.

The ``templates`` Directory
---------------------------

As mentioned before, this is for "library templates" that get referenced by the
ones that generate forward-facing HTML. I put all of these under a single
``templates/lib`` subdirectory (and avoid the use of ``lib`` in my routes), so
that library templates are effectively in a different namespace from the
route-serving ones.

Templates, and Templating
-------------------------

The standard Jinja2 templating engine used by Flask is supported, with the
wrinkle that I have a few helper routines (see ``lib/template.py`` for creating
a template renderer configured in ways that make more sense to me. Namely, it
searches the ``routes`` directory first, then ``templates``, allowing me to use
the former for a template corresponding to the Python code with the same base
name, and the latter for utility or library templates referenced by multiple
route-rendering templates.

The stock template renderer that Flask provides is left alone. I don't use it.
Somewhere the Flask docs say this renderer should be left alone, because some
Flask plugins expect it to exist.

The ``static`` Directory
------------------------

As with stock Flask, this is for serving static files.

The ``lib`` Directory
---------------------

This is for the common (and non view-specific) Python code called by the
view-layer ``*.py`` files in ``routes``. The controller code, if you will.
