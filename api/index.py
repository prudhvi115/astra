from study_platform.wsgi import application


def app(environ, start_response):
    path = environ.get('PATH_INFO', '')
    if path.startswith('/api/index'):
        environ['PATH_INFO'] = path[len('/api/index'):] or '/'
        if not environ['PATH_INFO'].startswith('/'):
            environ['PATH_INFO'] = '/' + environ['PATH_INFO']
    return application(environ, start_response)
