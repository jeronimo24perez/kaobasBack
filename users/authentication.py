from rest_framework.authentication import TokenAuthentication

class CookieTokenAuthentication(TokenAuthentication):
    def authenticate(self, request):
        # Primero intentamos el comportamiento estándar (Header Authorization)
        auth = super().authenticate(request)
        if auth is not None:
            return auth

        # Si no hay token en el header, lo buscamos en la cookie 'token'
        token = request.COOKIES.get('token')
        if not token:
            return None

        return self.authenticate_credentials(token)
