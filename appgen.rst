Appgen, a Flask Application Script Generator
============================================

It's always really annoyed me that most Python application frameworks
are too stupid to use file-based routing. Instead, you have to keep
repeating yourself, saying that route foo is served by function foo and
renders the FooData class with the template foo.html, over and over again.

Not only is this frustrating, it is error-prone, especially when
renaming takes place.

And there is no excuse. ASP.NET does file-based routing. Next.js does
file based routing. Java server pages does file based routing. Heck,
Apache has been doing file based routing since the earliest days of the
Web. Yet the Python world seems blissfully unaware of this. End of rant.

This script is my solution to that annoyance. It generates a script
(named app.py by default) that brings up routes defined by Python files
in a directory. The methods on the routes are defined by the callables
in each file (get, put, post, etc.) Any callables will work, they don't
have to be proper functions.

Because you might want to stick your own code into the generated
start-up file, you can create an app_head.py and app_tail.py file to
contain code to be pasted before and after the generated route
definitions, respectively.

Options exist to control the output and input somewhat. Type the --help
option to get a brief description of them.

Yes, I know there is a
`pip module <https://pypi.org/project/flask-fs-router/>`_ out there that
claims to do this. I don't like how it works. This is simpler, and has
the rules I want.

Generating an ``app.py`` file might seem hackish compared to generating routes
programmatically, but such an approach has the significant upside of causing all
routing ``*.py`` files to be imported and byte-compiled, providing a measure of
pre-launch sanity testing. Plus, the generated file can be examined to
double-check what routes have been found. Moreover, there don't seem to be any
huge downsides to this approach. Sure, one must manually regenerate ``app.py``
each time a file is added, removed, or renamed, but Python WSGI frameworks have
always required a server restart to implement route changes. A file regeneration
is a comparatively minor disruption compared to a restart.

Using Parts of the URL as Request Variables
-------------------------------------------

In flask, one can put elements of the route in angle brackets. Then they
act like variables and are presented to the route-handling function as
arguments. Flask supports this. Appgen, however, does not. This is for
the simple reason that I wrote appgen for my own use, and I am a
traditionalist and prefer to use query string parameters.

Name Mangling
-------------

For a route defined by route/sub/index.html containing support for a GET
request, appgen will define a route on an
endpoint named ``routes_sub_index_get`` . Basically, the ``.py``
extension gets stripped off, then every nonalphanumeric character in the
path is replaced by an underscore. It is possible to creatively create
directory trees with files in snake_case and directories matching some
of the words in the snake_case, and then name clashes may result. I did
nothing to address this problem; if this happens, the app launch will
crash and burn due to duplicated function names. I don't think it will
happen very often, and the few times that it does, it is easy enough to
do a little renaming and resolve the issue by hand.

Head and Tail Files
-------------------

Because one may want to do more than just serve routes in ``app.py``, appgen
will look for both an ``app_head.py`` and an ``app_tail.py`` when building
the routes. These files will be pasted verbatim into the generated ``app.py``
file before and after the route definitions.
