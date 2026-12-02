from django.test import TestCase
from django.urls import reverse


class CoreViewsTests(TestCase):
    """Testes básicos das rotas principais e templates do sistema UBS."""

    def test_index_renders_successfully(self):
        """A página inicial deve responder 200 e herdar o layout base."""
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'UBS System')
        self.assertContains(response, 'Bem-vindo ao Sistema de Gestão UBS')

    def test_base_renders_successfully(self):
        """A rota /base/ deve responder 200 sem erros de reversão de URL."""
        response = self.client.get(reverse('base'))
        self.assertEqual(response.status_code, 200)

    def test_unknown_route_returns_404(self):
        """Rotas inexistentes devem retornar 404 (sem captura coringa de mídia)."""
        response = self.client.get('/rota-inexistente/')
        self.assertEqual(response.status_code, 404)

    def test_admin_login_accessible(self):
        """O painel administrativo deve estar acessível após as migrações."""
        response = self.client.get('/admin/login/')
        self.assertEqual(response.status_code, 200)
