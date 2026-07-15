
from app.services.customer_service import CustomerService
from app.models.customer import Customer
from unittest.mock import Mock

def test_get_customer_by_id_returns_customer():
    repository = Mock()

    repository.get_by_id.return_value = Mock(
        customer_id=1,
        first_name="John",
        last_name="Smith",
        email="john@test.com",
        city="Manchester",
        country="UK",
        created_date="2026-06-21"
    )

    service = CustomerService(repository)

    result = service.get_customer_by_id(1)

    assert result.firstName == "John"
    assert result.city == "Manchester"