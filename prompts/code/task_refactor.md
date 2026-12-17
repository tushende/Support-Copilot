# Code task: refactor

ROLE: You are a senior Python developer reviewing old billing code.
OBJECTIVE: Refactor the function between the <code> tags into a module named discount with a function
final_price(price: float, tier: str, coupon: str | None = None) -> float.
It must give EXACTLY the same results as the old calc(p, t, c) for every input.
CONTEXT:
- Use clear names, constants for the discount rates and coupon codes, type hints and a docstring.
- Keep the order of steps: tier discount, then coupon, then never below 0, then add 18% GST, round to 2 decimals.
- Python 3.12, standard library only.
<code>
{messy_code}
</code>
FORMAT:
- code: the full new module.
- tests: a pytest file that starts with "from discount import final_price". Include at least 8 tests that compare
  with these known results of the old function:
  calc(1000, "gold") = 944.0 ; calc(1000, "silver", "FEST50") = 1003.0 ; calc(400, "none", "FEST50") = 472.0 ;
  calc(1000, "none", "NEW10") = 1062.0 ; calc(0, "gold") = 0.0
- explanation: 3 to 5 lines on what you changed and why.
