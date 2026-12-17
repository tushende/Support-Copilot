# Search evaluation (2026-12-17 09:25)

Vector search: hit@1 12/13, hit@3 13/13.  Keyword search: hit@1 8/13, hit@3 10/13.

| Question | Expected | Vector top 3 | Result | Keyword top 3 |
|---|---|---|---|---|
| I paid twice for one order, when do I get the money back? | refund_policy.md | refund_policy.md, payments.md, returns_exchanges.md | hit | payments.md, account_settings.md, loyalty_rewards.md |
| UPI payment failed but my bank shows the debit | payments.md | payments.md, refund_policy.md, delivery_areas.md | hit | payments.md, app_troubleshooting.md, password_reset.md |
| can I split the cost into monthly instalments | payments.md | payments.md, refund_policy.md, returns_exchanges.md | hit | payments.md, refund_policy.md |
| how many days do I have to send back shoes | returns_exchanges.md | returns_exchanges.md, shipping.md, refund_policy.md | hit | payments.md, returns_exchanges.md, app_troubleshooting.md |
| the courier marked it delivered but nothing came | delivery_areas.md | delivery_areas.md, shipping.md, returns_exchanges.md | hit | delivery_areas.md, returns_exchanges.md |
| do you ship to Port Blair | delivery_areas.md | delivery_areas.md, returns_exchanges.md, payments.md | hit | - |
| my reset link stopped working | password_reset.md | password_reset.md, account_settings.md, data_privacy.md | hit | password_reset.md |
| how do I switch on OTP for new devices | account_settings.md | account_settings.md, password_reset.md, payments.md | hit | account_settings.md, returns_exchanges.md |
| app shuts down when I open it | app_troubleshooting.md | app_troubleshooting.md, account_settings.md, payments.md | hit | app_troubleshooting.md, delivery_areas.md |
| coupon code not accepted at checkout | loyalty_rewards.md | loyalty_rewards.md, payments.md, app_troubleshooting.md | hit | loyalty_rewards.md, app_troubleshooting.md, payments.md |
| how fast must you reply to an urgent ticket | sla.md | sla.md, escalation.md, data_privacy.md | hit | app_troubleshooting.md, account_settings.md, data_privacy.md |
| who should handle a hacked account | escalation.md | data_privacy.md, escalation.md, password_reset.md | top3 | account_settings.md, data_privacy.md, escalation.md |
| Am I eligibale as customer to get loyalty rewards or coupon | loyalty_rewards.md | loyalty_rewards.md, payments.md, returns_exchanges.md | hit | loyalty_rewards.md, app_troubleshooting.md, escalation.md |

## Why did the misses fail? (write one line each)

- 
