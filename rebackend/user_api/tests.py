from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()

VALID_USER = {
    'email': 'ama@example.com',
    'username': 'ama',
    'password': 'a-Strong-pass-42',
}


class ApiTestCase(APITestCase):
    def setUp(self):
        # Report server errors as a 500 response, as a real client would see.
        self.client.raise_request_exception = False

    def register(self, **overrides):
        return self.client.post(
            '/api/register', {**VALID_USER, **overrides}, format='json')

    def login(self, **overrides):
        credentials = {
            'email': VALID_USER['email'],
            'password': VALID_USER['password'],
        }
        return self.client.post(
            '/api/login', {**credentials, **overrides}, format='json')


class RegisterTests(ApiTestCase):
    def test_creates_user_with_hashed_password(self):
        response = self.register()
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        user = User.objects.get(email=VALID_USER['email'])
        self.assertEqual(user.username, VALID_USER['username'])
        self.assertNotEqual(user.password, VALID_USER['password'])
        self.assertTrue(user.check_password(VALID_USER['password']))

    def test_response_does_not_contain_password(self):
        self.assertEqual(
            self.register().json(),
            {'email': VALID_USER['email'], 'username': VALID_USER['username']})

    def test_cannot_make_yourself_superuser(self):
        self.register(is_superuser=True, is_staff=True)
        user = User.objects.get(email=VALID_USER['email'])
        self.assertFalse(user.is_superuser)

    def test_duplicate_email_is_rejected(self):
        self.register()
        response = self.register(username='someone-else')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.json())

    def test_duplicate_email_with_different_domain_case_is_rejected(self):
        self.register()
        response = self.register(email='ama@EXAMPLE.com')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_missing_fields_are_reported(self):
        response = self.client.post('/api/register', {}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            set(response.json()), {'email', 'username', 'password'})

    def test_short_password_is_rejected(self):
        response = self.register(password='x9-kq')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('password', response.json())

    def test_common_password_is_rejected(self):
        response = self.register(password='password123')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('password', response.json())


class SessionTests(ApiTestCase):
    def setUp(self):
        super().setUp()
        User.objects.create_user(**VALID_USER)

    def test_login_starts_session(self):
        response = self.login()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        response = self.client.get('/api/user')
        self.assertEqual(response.json(), {'user': {
            'email': VALID_USER['email'], 'username': VALID_USER['username']}})

    def test_login_response_does_not_contain_password(self):
        self.assertNotIn('password', self.login().json())

    def test_wrong_password_is_rejected(self):
        response = self.login(password='not-the-password')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_unknown_email_gets_same_answer_as_wrong_password(self):
        unknown = self.login(email='nobody@example.com')
        wrong = self.login(password='not-the-password')
        self.assertEqual(unknown.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(unknown.json(), wrong.json())

    def test_login_with_missing_password_is_rejected(self):
        response = self.client.post(
            '/api/login', {'email': VALID_USER['email']}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_logout_ends_session(self):
        self.login()
        self.assertEqual(
            self.client.post('/api/logout').status_code, status.HTTP_200_OK)
        self.assertEqual(
            self.client.get('/api/user').status_code, status.HTTP_403_FORBIDDEN)

    def test_profile_requires_login(self):
        self.assertEqual(
            self.client.get('/api/user').status_code, status.HTTP_403_FORBIDDEN)


class SuperuserTests(APITestCase):
    def test_superuser_can_open_admin(self):
        User.objects.create_superuser(**VALID_USER)
        self.client.login(
            username=VALID_USER['email'], password=VALID_USER['password'])
        self.assertEqual(
            self.client.get('/admin/').status_code, status.HTTP_200_OK)
