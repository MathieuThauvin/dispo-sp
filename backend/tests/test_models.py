import pytest
from planning.models import User


@pytest.mark.django_db
def test_user_creation():
    u = User.objects.create_user(username='foo', email='foo@example.com', password='bar')
    assert u.email == 'foo@example.com'
