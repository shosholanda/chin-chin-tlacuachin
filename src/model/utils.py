'''Funciones útiles '''
from flask import jsonify

def json_response(success=True, data=None, message='', status=200):
    response = {
        'success': success,
        'message': message
    }
    if data:
        response['data'] = data
    return jsonify(response), status



