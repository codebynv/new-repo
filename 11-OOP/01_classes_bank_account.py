"""Classes, encapsulation, and validation using a BankAccount model.

Level: Beginner
Author: Nirav Vala

Sample Output:
    BankAccount(owner='Nirav Vala', balance=1350.00)
    BankAccount(owner='Asha', balance=650.00)
"""


class BankAccount:
    """Represents a simple bank account with invariant checks."""

    bank_name = "Python Learning Bank"

    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:
        cleaned_owner = owner.strip()
        if not cleaned_owner:
            raise ValueError("owner name cannot be empty")
        if initial_balance < 0:
            raise ValueError("initial_balance cannot be negative")

        self.owner = cleaned_owner
        self._balance = float(initial_balance)
        self._transactions: list[str] = [f"OPEN:{self._balance:.2f}"]

    @property
    def balance(self) -> float:
        """Read-only current account balance."""
        return self._balance

    def deposit(self, amount: float) -> float:
        """Add a positive amount to the account and return new balance."""
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self._balance += amount
        self._transactions.append(f"DEPOSIT:+{amount:.2f}")
        return self._balance

    def withdraw(self, amount: float) -> float:
        """Subtract a positive amount if sufficient funds exist."""
        if amount <= 0:
            raise ValueError("withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount
        self._transactions.append(f"WITHDRAW:-{amount:.2f}")
        return self._balance

    def transfer_to(self, recipient: "BankAccount", amount: float) -> None:
        """Atomically transfer funds from this account to `recipient`."""
        if recipient is self:
            raise ValueError("cannot transfer to the same account")
        self.withdraw(amount)
        recipient.deposit(amount)

    def statement(self) -> list[str]:
        """Return a copy of the transaction history."""
        return self._transactions.copy()

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance:.2f})"


def main() -> None:
    """Demonstrate BankAccount operations and invariant enforcement."""
    nirav = BankAccount("Nirav Vala", 1000.0)
    asha = BankAccount("Asha", 500.0)

    nirav.deposit(500.0)
    nirav.transfer_to(asha, 150.0)

    assert nirav.balance == 1350.0
    assert asha.balance == 650.0

    print(nirav)
    print(asha)
    print("Nirav statement:", nirav.statement())


if __name__ == "__main__":
    main()
