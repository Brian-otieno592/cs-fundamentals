#!/usr/bin/env python3
"""
oop_practice.py
Original practice exercises — MIT 6.100L, Object-Oriented Programming

Not a course problem-set solution. Written independently to exercise:
encapsulation, inheritance, polymorphism, and operator overloading.

Run directly: python3 oop_practice.py
"""


class Account:
    """
    A simple bank account demonstrating encapsulation: callers interact
    through deposit()/withdraw()/balance, never by touching _balance
    directly. The underscore is Python's convention for "internal", not
    an enforced access control.
    """

    def __init__(self, owner: str, opening_balance: float = 0.0):
        self.owner = owner
        self._balance = opening_balance            # "protected" by convention
        self._history = []

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self._balance += amount
        self._history.append(f"+{amount:.2f}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError(f"insufficient funds: balance is {self._balance:.2f}")
        self._balance -= amount
        self._history.append(f"-{amount:.2f}")

    @property
    def balance(self) -> float:
        return self._balance

    def __str__(self) -> str:
        return f"Account({self.owner}): {self._balance:.2f}"

    def __repr__(self) -> str:
        return f"Account(owner={self.owner!r}, balance={self._balance:.2f})"


class SavingsAccount(Account):
    """
    Inheritance: SavingsAccount is-a Account, adding interest behavior
    without duplicating deposit/withdraw/balance logic.
    """

    def __init__(self, owner: str, opening_balance: float = 0.0, rate: float = 0.02):
        super().__init__(owner, opening_balance)
        self.rate = rate

    def apply_interest(self) -> None:
        interest = self._balance * self.rate
        self.deposit(interest)                      # reuses parent's deposit logic


class Shape:
    """Base class establishing a common interface: every Shape has an area."""

    def area(self) -> float:
        raise NotImplementedError("subclasses must implement area()")

    def __str__(self) -> str:
        return f"{self.__class__.__name__}(area={self.area():.2f})"


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        import math
        return math.pi * self.radius ** 2


class Square(Rectangle):
    """
    Square is-a Rectangle (a square satisfies every property of a
    rectangle), reusing Rectangle's area() with no override needed —
    this is polymorphism: total_area() below works on any Shape subclass
    without knowing which one it is.
    """

    def __init__(self, side: float):
        super().__init__(side, side)


def total_area(shapes: list) -> float:
    """
    Polymorphism in action: this function calls shape.area() on every
    item without checking its type. Each object knows how to compute
    its own area; the caller doesn't need to know how.
    """
    return sum(shape.area() for shape in shapes)


def _self_test():
    acc = Account("Brian", 100.0)
    acc.deposit(50)
    acc.withdraw(30)
    assert acc.balance == 120.0

    try:
        acc.withdraw(10_000)
        assert False, "should have raised ValueError"
    except ValueError:
        pass                                          # expected

    sav = SavingsAccount("Brian", 1000.0, rate=0.05)
    sav.apply_interest()
    assert sav.balance == 1050.0

    shapes = [Rectangle(3, 4), Circle(2), Square(5)]
    expected = (3 * 4) + (3.14159265 * 2 ** 2) + (5 * 5)
    assert abs(total_area(shapes) - expected) < 0.01

    for s in shapes:
        print(s)

    print(f"Total area across {len(shapes)} shapes: {total_area(shapes):.2f}")
    print("All self-tests passed.")


if __name__ == "__main__":
    _self_test()
