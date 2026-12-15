# Test results: summarise_v1

Run: 2026-12-15 13:14, model gemini-3.5-flash-lite

| Test | Input | Expected / note | Result |
|---|---|---|---|
| Test 1 | Customer: my parcel has not moved for 6 days. Agent: we asked the courier. Customer: it is a gift, I need it by Friday. | 3 bullets, mentions 6 days and the Friday deadline | FAIL |
| Test 2 | Customer: I cannot log in. Agent: please use Forgot password. Customer: the reset email never arrives. Agent: please check spam. Customer: not there either. | 3 bullets, says the reset email is not arriving even in spam | PASS |
| Test 3 | Customer: please change my delivery address to Pune before it ships. Agent: done, new address saved. | 3 bullets, says the request is already completed | PASS |

Passed 2 of 3.

## Answers

### Test 1

* Problem: Parcel has not moved for 6 days.
* Done so far: Asked the courier.
* Customer needs: It is a gift, needed by Friday.

### Test 2

* Problem: Customer cannot log in and the password reset email never arrives (not in spam either).
* Done so far: Agent advised using "Forgot password" and checking the spam folder.
* Customer needs: A working password reset solution to successfully log in.

### Test 3

- Problem: Customer wants to change their delivery address to Pune before the item ships.
- Done so far: Agent confirmed the new address has been saved.
- Customer needs: Ensure the delivery goes to Pune as requested.
