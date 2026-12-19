from study_platform.wsgi import application
from django.core.management import call_command

call_command('migrate', interactive=False, verbosity=0)


def app(environ, start_response):
    path = environ.get('PATH_INFO', '')
    if path.startswith('/api/index.py'):
        environ['PATH_INFO'] = path[len('/api/index.py'):] or '/'
        if not environ['PATH_INFO'].startswith('/'):
            environ['PATH_INFO'] = '/' + environ['PATH_INFO']
    elif path.startswith('/api/index'):
        environ['PATH_INFO'] = path[len('/api/index'):] or '/'
        if not environ['PATH_INFO'].startswith('/'):
            environ['PATH_INFO'] = '/' + environ['PATH_INFO']
    if environ.get('SCRIPT_NAME') == '/api/index':
        environ['SCRIPT_NAME'] = ''
    return application(environ, start_response)
