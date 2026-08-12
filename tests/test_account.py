import pytest

from student_account.account import BankAccount


def test_create_account_with_valid_owner_and_balance():

    account = BankAccount("Alice", 100)

    assert account.owner == "Alice"

    assert account.balance == 100

    assert account.transaction_count == 0

def test_create_account_with_empty_owner():

    with pytest.raises(ValueError):

        BankAccount("")

def test_create_account_with_whitespace_owner():

    with pytest.raises(ValueError):

        BankAccount("   ")

def test_create_account_with_negative_opening_balance():

    with pytest.raises(ValueError):

        BankAccount("Alice",-1000)

def test_deposit_increases_balance():

    account = BankAccount("Alice", 100)

    new_balance = account.deposit(50)

    assert new_balance == 150

    assert account.balance == 150

    assert account.transaction_count == 1

@pytest.mark.parametrize("amount",[0,-1,-100])

def test_invalid_deposit_amounts(amount):

    account=BankAccount("Alice")

    with pytest.raises(ValueError):

        account.deposit(amount)

def test_withdraw_reduces_balance():

    account = BankAccount("Alice", 100)

    new_balance = account.withdraw(40)

    assert new_balance == 60

    assert account.balance == 60

    assert account.transaction_count == 1

@pytest.mark.parametrize("amount", [0, -5, -100])

def test_invalid_withdrawal_amounts(amount):

    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError):

        account.withdraw(amount)

def test_withdraw_insufficient_funds():

    account = BankAccount("Alice", 50)

    with pytest.raises(ValueError):

        account.withdraw(100)

def test_transfer_between_accounts():

    source = BankAccount("Alice", 200)

    target = BankAccount("Bob", 50)

    remaining = source.transfer_to(target, 75)

    assert remaining == 125

    assert source.balance == 125

    assert target.balance == 125

    assert source.transaction_count == 1

    assert target.transaction_count == 1

def test_transfer_invalid_target():

    account = BankAccount("Alice", 100)

    with pytest.raises(TypeError):

        account.transfer_to("not-an-account", 50)

def test_transfer_insufficient_funds():

    source = BankAccount("Alice", 20)

    target = BankAccount("Bob", 50)

    with pytest.raises(ValueError):

        source.transfer_to(target, 100)

def test_monthly_interest_updates_balance():

    account = BankAccount("Alice", 1200)

    interest = account.monthly_interest(0.12)

    assert interest == pytest.approx(12.0)

    assert account.balance == pytest.approx(1212.0)

    assert account.transaction_count == 1

def test_monthly_interest_zero_rate():

    account = BankAccount("Alice", 1000)

    interest = account.monthly_interest(0)

    assert interest == 0

    assert account.balance == 1000

    assert account.transaction_count == 1

def test_monthly_interest_negative_rate():

    account = BankAccount("Alice", 1000)

    with pytest.raises(ValueError):

        account.monthly_interest(-0.01)

def test_statement_with_no_transactions():

    account = BankAccount("Alice", 100)

    statement = account.statement()

    assert "Owner: Alice" in statement

    assert "Balance: 100.00" in statement

    assert "Transactions: 0" in statement

    assert "No transactions." in statement

def test_statement_with_transactions():

    account = BankAccount("Alice", 100)

    account.deposit(50)

    account.withdraw(25)

    statement = account.statement()

    assert "Owner: Alice" in statement

    assert "Balance: 125.00" in statement

    assert "Transactions: 2" in statement

    assert "No transactions." not in statement

def test_transaction_count_tracks_all_operations():

    account = BankAccount("Alice", 100)

    account.deposit(50)

    account.withdraw(20)

    account.monthly_interest(0.12)

    assert account.transaction_count == 3

