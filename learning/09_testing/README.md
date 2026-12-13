# 9. Testing - prove your code works, every time, automatically

> Status: Upcoming. Starts after Linux (topic 8). You have already used a tiny test runner: the self-check in the `practice_problems.py` files of topics 1-3.

## Why it matters (real life)

A good cook tastes the food while cooking, not after the guests complain. Car
companies crash-test cars before selling them. Tests are small programs that check
your program, so a bug is caught on your laptop in 2 seconds instead of by a customer
who was charged twice.

## Subdivisions

| # | Subtopic | Real-life example | Key syntax / commands |
|---|----------|-------------------|-----------------------|
| 1 | Why test | Tasting the sambar before serving 100 guests | test = code that checks code |
| 2 | Manual vs automated testing | Checking every room light by hand each night vs a timer that checks for you | scripts that run in seconds, every time |
| 3 | `assert` | The ticket checker: "this must be true, or stop the train" | `assert total == 150, "wrong total"` |
| 4 | `unittest` (built in) | A printed exam paper with fixed questions | `class TestCart(unittest.TestCase)`, `self.assertEqual` |
| 5 | `pytest` basics | The same exam, but shorter to write and nicer report cards | `def test_total():`, `pytest -v` |
| 6 | Fixtures | Setting the table before every meal so each test starts fresh | `@pytest.fixture` |
| 7 | Parametrize | One recipe tested with many ingredient amounts | `@pytest.mark.parametrize("units, bill", [...])` |
| 8 | Mocking | A driving-school car with a dummy brake for the instructor: fake the slow or risky part | `unittest.mock.patch`, `Mock()` |
| 9 | Testing APIs and DB code | A mystery shopper placing a test order without real money | test client, test database, `requests` against a local server |
| 10 | Test coverage | A checklist showing which rooms the cleaner never entered | `pytest --cov` |
| 11 | TDD (test-driven development) | Writing the exam questions before teaching the class | red -> green -> refactor |

## Syntax cheat sheet (preview)

```python
# cart.py
def cart_total(prices, discount_percent=0):
    total = sum(prices)
    return round(total - total * discount_percent / 100, 2)
```

```python
# test_cart.py   (pip install pytest, then run:  pytest -v)
import pytest
from cart import cart_total

def test_total_without_discount():
    assert cart_total([100, 50]) == 150          # passes if True

def test_empty_cart_is_zero():
    assert cart_total([]) == 0                   # edge case: empty input

@pytest.mark.parametrize("discount, expected", [(0, 200), (10, 180), (50, 100)])
def test_discounts(discount, expected):
    assert cart_total([200], discount) == expected   # 3 tests from one function

def test_bad_price_raises():
    with pytest.raises(TypeError):               # we EXPECT an error here
        cart_total(["abc", 10])
```

### What makes a good test

| Good test | Why |
|-----------|-----|
| Tests one thing, with a clear name (`test_empty_cart_is_zero`) | When it fails, the name tells you what broke |
| Covers edge cases: 0, empty, negative, very large, wrong type | Bugs live at the edges |
| Gives the same result every run | A test that fails "sometimes" is ignored by everyone |
| Runs fast and needs no internet | So you run it after every change |

## Practice

Lessons are created one subtopic at a time when you reach this topic: type
`/teach-lesson` in Claude Code.

Warm-up questions to think about now (write answers in
`learning/09_testing/my_solutions/warmup.md`):

1. Open `learning/01_python/practice_problems.py` and read its self-check code at the
   bottom. Which part plays the role of `assert`? What do `[PASS]`, `[FAIL]` and
   `[TODO]` correspond to in pytest?
2. For an electricity bill function, write 5 inputs you would test, and say why you
   picked each one (hint: think about the slab borders).
3. Your code sends an SMS after an order. Why would you NOT want your tests to send a
   real SMS? What would you do instead?
4. Write the test for a function BEFORE the function exists. What does that force
   you to decide first?

## Final projects

1. **Test the shop (thread project)** - write pytest tests in `learning/shop_project/tests/`
   for the models, CRUD and API: adding the same product twice, ordering more than the
   stock, cancelling an order. Database tests use a separate test database,
   `learning_shop_test`, never `learning_shop`. Aim for 15+ tests, all passing.
2. **Test the HTTP lessons' server** - start `06_http/shop_server.py` in a fixture and
   test every endpoint: correct status codes, JSON shape, and error cases (unknown
   item, missing field, wrong token).
3. **TDD kata** - build a train ticket fare calculator (age-based discounts, Tatkal
   charge, berth preference) writing each test first. Commit after every green test
   and look at the Git history at the end.
