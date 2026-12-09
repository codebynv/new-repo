"""Custom domain exception hierarchy and exception chaining (raise ... from).

Level: Intermediate
Author: Nirav Vala

Sample Output:
    Caught InsufficientFundsError: Need 500.00, available 200.00
    Caught PaymentGatewayError caused by KeyError
"""


class PaymentError(Exception):
    """Base exception for all payment domain errors."""


class InvalidAmountError(PaymentError):
    """Raised when a payment amount is zero or negative."""


class InsufficientFundsError(PaymentError):
    """Raised when wallet balance cannot cover requested amount."""

    def __init__(self, requested: float, available: float) -> None:
        self.requested = requested
        self.available = available
        super().__init__(
            f"Need {requested:.2f}, available {available:.2f}"
        )


class UnknownAccountError(PaymentError):
    """Raised when an account lookup fails, preserving root cause."""


def process_payment(
    accounts: dict[str, float],
    account_id: str,
    amount: float,
) -> float:
    """Debit `amount` from `account_id` using explicit custom exceptions."""
    if amount <= 0:
        raise InvalidAmountError(f"Amount must be positive, got {amount}")

    try:
        balance = accounts[account_id]
    except KeyError as exc:
        raise UnknownAccountError(f"Account '{account_id}' not found") from exc

    if amount > balance:
        raise InsufficientFundsError(requested=amount, available=balance)

    accounts[account_id] = round(balance - amount, 2)
    return accounts[account_id]


def main() -> None:
    """Demonstrate custom exceptions and preserved __cause__ chaining."""
    wallets = {"acct-1": 200.0}
    assert process_payment(wallets, "acct-1", 50.0) == 150.0

    try:
        process_payment(wallets, "acct-1", 500.0)
    except InsufficientFundsError as exc:
        print("Caught InsufficientFundsError:", exc)

    try:
        process_payment(wallets, "missing", 10.0)
    except UnknownAccountError as exc:
        assert isinstance(exc.__cause__, KeyError)
        print(f"Caught UnknownAccountError caused by {type(exc.__cause__).__name__}")


if __name__ == "__main__":
    main()
