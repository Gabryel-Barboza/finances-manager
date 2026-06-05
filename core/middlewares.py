class AuditLogMiddleware:
    """
    Middleware de auditoria que loga todas as requisições.

    Intercepta cada requisição HTTP, registra o usuário (ou
    'Anônimo' para não autenticados), método HTTP, rota acessada
    e status code da resposta. Útil para depuração e monitoramento.

    A saída é via print no terminal do servidor Django.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = request.user
        message = 'Usuário Anônimo fez uma'

        if request.user.is_authenticated:
            message = f'Usuário {user.email} fez uma '

        response = self.get_response(request)

        print(
            f'[AUDITORIA] {message} requisição {request.method.upper()} '
            f'na rota {request.path} - Status Code {response.status_code}'
        )

        return response
