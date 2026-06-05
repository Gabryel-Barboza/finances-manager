from django.apps import AppConfig


class BankConfig(AppConfig):
    name = 'bank'

    def ready(self):
        """
        Importa os signals no momento da inicialização da app.

        Necessário para que os @receiver decorados em signals.py
        sejam registrados no dispatch do Django. Sem este import,
        os signals nunca seriam conectados.
        """
        from . import signals as _signals  # noqa: F401
