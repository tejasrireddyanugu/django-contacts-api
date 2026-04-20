from rest_framework.response import Response

def success_response(data):
    return Response({
        "status": "success",
        "data": data
    })

def error_response(message):
    return Response({
        "status": "error",
        "message": message
    })
