from . import entityService 

@entityService.route('/hello')
def hello():
    return "<b>hello world</b> <br> hello again"

@entityService.route('/list')
def list(): 
    return 

