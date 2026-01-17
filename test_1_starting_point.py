"""Characterization Tests für approve_order - AI-generiert."""
from approvaltests import verify_all_combinations_with_labeled_input

from order_approval import Order, User, Item, approve_order


def call_approve_order(
    is_premium: bool,
    is_admin: bool,
    is_trial: bool,
    user_region: str,
    amount: float,
    has_discount: bool,
    order_type: str,
    currency: str,
    has_negative_item: bool,
) -> str:
    """Helper für kombinatorische Tests."""
    items = [Item("Test", 100.0)]
    if has_negative_item:
        items.append(Item("Negative", -10.0))

    user = User(
        is_premium=is_premium,
        is_admin=is_admin,
        is_trial=is_trial,
        region=user_region,
    )

    order = Order(
        amount=amount,
        has_discount=has_discount,
        region="US",  # Order.region wird nicht verwendet
        currency=currency,
        type=order_type,
        items=items,
    )

    return approve_order(order, user)


def test_approve_order_all_combinations():
    verify_all_combinations_with_labeled_input(
        call_approve_order,
        is_premium=[True, False],
        is_admin=[True, False],
        is_trial=[True, False],
        user_region=["EU", "US"],
        amount=[500, 1500],  # ≤1000 vs >1000
        has_discount=[True, False],
        order_type=["bulk", "normal"],
        currency=["EUR", "USD"],
        has_negative_item=[True, False],
    )
