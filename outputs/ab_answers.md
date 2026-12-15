# A/B answers: weak vs strong prompts


## Task 1: refund explanation - WEAK

**Prompt:**

Write about refunds.

**Answer:**

A **refund** is the repayment of funds to a customer who is dissatisfied with a product or service, or who was incorrectly charged. In modern commerce—especially with the rise of e-commerce—refunds are a critical bridge of trust between buyers and sellers. 

Here is a comprehensive breakdown of how refunds work, consumer rights, business strategies, and how to navigate the process.

---

### 1. Why Refunds Happen
Refunds are triggered by a variety of circumstances, ranging from logisitical errors to changing consumer minds:
* **Defective or Damaged Goods:** The item arrived broken, torn, or non-functional.
* **Item Not as Described:** The product’s size, color, quality, or features differ significantly from what was advertised.
* **Buyer’s Remorse:** The customer simply changed their mind, no longer needs the item, or found a better price elsewhere.
* **Shipping & Delivery Issues:** The package was lost in transit, arrived far later than promised, or contained the wrong items.
* **Billing Errors:** The customer was double-charged, billed for a canceled subscription, or charged an incorrect amount.

---

### 2. Types of Refund Policies
Businesses adopt different policies depending on their business model, profit margins, and industry standards:

* **Full Money-Back Guarantee:** The customer receives 100% of their money back via the original payment method.
* **Store Credit:** The customer is refunded in the form of a gift card or account credit, ensuring the money remains with the business.
* **Exchanges Only:** The customer can swap the item for an identical one or a product of equal value.
* **Partial Refunds:** The seller returns a portion of the price—often used if the item has minor flaws the customer accepts, or to cover restocking fees.
* **No Refund / "All Sales Final":** Common for clearance items, perishable goods, custom products, or downloadable digital media.

---

### 3. Consumer Rights & Legal Protections
Refund laws vary significantly by region and medium (in-store vs. online):

* **The European Union & UK:** Consumers have strong protections under the *Consumer Rights Act* and *EU Consumer Rights Directive*. For online purchases, buyers generally have a **14-day "cooling-off" period** to cancel and request a refund for any reason. If an item is faulty, consumers have a statutory right to a repair, replacement, or refund.
* **The United States:** Federal law does not mandate refunds unless the product is defective or the merchant fails to deliver goods on time. However, state laws (like in California or New York) require stores to clearly post their return policies. If no policy is displayed, stores are often legally obligated to offer a full refund within a set timeframe.
* **Credit Card Protection (Chargebacks):** If a business refuses to grant a valid refund, consumers often have a legal safety net through their bank or credit card provider. They can initiate a **chargeback**, claiming the merchant failed to provide the agreed-upon goods or services.

---

### 4. How Consumers Can Successfully Request a Refund
If you need to return a product or request money back, following these steps increases your chances of a quick resolution:

1. **Review the Policy:** Read the seller’s return policy to know the timeframe (e.g., 30 days), required condition of the item, and who pays for return shipping.
2. **Gather Proof:** Keep receipts, order confirmation emails, tracking numbers, and clear photos/videos if the item is damaged.
3. **Contact Support Early:** Reach out to customer service as soon as you notice an issue. 
4. **Be Clear and Polite:** Clearly state the problem, what outcome you expect (refund, replacement), and attach relevant evidence.
5. **Escalate if Needed:** If customer support is unhelpful, escalate the issue to a supervisor, use platform resolution tools (like PayPal or eBay Buyer Protection), or contact your card issuer.

---

### 5. Why Refunds Matter for Businesses
While refunds represent lost short-term revenue, a clear and fair refund policy is a powerful business tool:

* **Builds Trust:** Customers are much more likely to buy from a brand if they know they can return the item risk-free.
* **Improves Retention:** A smooth refund process turns an unhappy customer into a loyal one. Studies show that a positive return experience leads to repeat business.
* **Provides Valuable Feedback:** High refund rates on a specific item signal manufacturing flaws, poor sizing descriptions, or shipping issues that need fixing.
* **Prevents Fraud:** Businesses must balance good customer service with fraud prevention to protect against "wardrobing" (buying an item, using it once, and returning it) or counterfeit returns.

---

### Summary
Refunds are more than just financial transactions; they are a fundamental component of consumer confidence. For buyers, knowing your rights and keeping records ensures protection against bad purchases. For businesses, treating refunds as an opportunity for excellent service rather than just a financial loss is key to long-term success.


## Task 1: refund explanation - STRONG

**Prompt:**

Role: customer support writer.
Task: write a 3-sentence customer-facing explanation of our refund policy.
Context: annual plans can be refunded within 30 days, monthly plans within 7 days, duplicate charges are refunded in full within 5 business days.
Constraints: friendly, no jargon, no promises beyond the policy.
Format: plain text, exactly 3 sentences.

**Answer:**

We offer full refunds on annual plans within 30 days of purchase and on monthly plans within 7 days. If you ever notice a duplicate charge on your account, we will process a full refund within 5 business days. Please reach out to our friendly support team if you need any help with your refund!


## Task 2: fix a ticket - WEAK

**Prompt:**

Fix this ticket: The export button does nothing in Firefox.

**Answer:**

This is one of the most common browser-specific bugs in web development. 

In **Firefox**, programmatically clicking a dynamically created `<a>` element (used for triggering file downloads) **will fail silently if the element is not attached to the DOM (Document Object Model).** Chrome, Edge, and Safari allow you to click unattached elements, but Firefox strictly requires them to be appended to the page.

Here is how to fix it, along with other potential secondary causes.

---

### Cause 1: The `<a>` element is not appended to the DOM (Most Likely)

#### ❌ Broken Code (Works in Chrome, fails in Firefox):
```javascript
const blob = new Blob([data], { type: 'text/csv' });
const url = window.URL.createObjectURL(blob);

const a = document.createElement('a');
a.href = url;
a.download = 'export.csv';
a.click(); // ❌ Firefox ignores this because 'a' is not in the DOM!
```

#### ✅ Fixed Code:
```javascript
const blob = new Blob([data], { type: 'text/csv' });
const url = window.URL.createObjectURL(blob);

const a = document.createElement('a');
a.href = url;
a.download = 'export.csv';

// FIX FOR FIREFOX: Append to body before clicking
document.body.appendChild(a); 
a.click();

// Cleanup
document.body.removeChild(a);
window.URL.revokeObjectURL(url);
```

---

### Cause 2: `URL.revokeObjectURL()` is running too fast

Firefox is slower at initiating the download than Chrome. If you call `URL.revokeObjectURL(url)` immediately after `.click()`, Firefox will destroy the memory reference before the browser starts downloading the file.

#### ✅ Fixed Code (Add a slight delay):
```javascript
document.body.appendChild(a);
a.click();

// FIX: Wrap cleanup in a setTimeout for Firefox
setTimeout(() => {
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
}, 100);
```

---

### Cause 3: Asynchronous `window.open()` blocked by Popup Blocker

If your export button calls an API to get a URL and then uses `window.open(downloadUrl)`, Firefox's built-in popup blocker will block it because the window opening didn't happen *immediately* inside the user's click event handler.

#### ✅ Fixed Code:
Open a blank window **synchronously** when the user clicks, then set its location once the API responds:

```javascript
// On button click:
exportButton.addEventListener('click', async () => {
    // 1. Open blank tab immediately to satisfy Firefox's popup blocker
    const newTab = window.open('about:blank', '_blank');

    try {
        // 2. Fetch the file/URL asynchronously
        const response = await fetchExportData(); 
        
        // 3. Redirect the pre-opened tab
        newTab.location.href = response.downloadUrl;
    } catch (error) {
        newTab.close(); // Close tab if API fails
        console.error('Export failed', error);
    }
});
```

---

### Troubleshooting Checklist if it's still not working:

1. **Open Firefox DevTools (F12) -> Console:**
   * Look for **Content Security Policy (CSP)** violations. Firefox strictly enforces CSP rules like `blob:` or `data:` URLs if they are restricted by your server headers.
2. **Check the Network Tab:**
   * Verify that the API request actually fires and returns a `200 OK` status in Firefox (sometimes CORS issues occur specifically in Firefox).
3. **Form Submissions:**
   * If the export button is inside a `<form>`, ensure your click handler includes `event.preventDefault()`. Otherwise, Firefox might be submitting the form and cancelling the JavaScript download action.


## Task 2: fix a ticket - STRONG

**Prompt:**

Role: support triage assistant.
Task: read the ticket between triple quotes and give the likely cause and the next step.
Constraints: at most 2 sentences; never ask the customer for passwords.
Format: Cause: ... Next step: ...
"""The export button does nothing in Firefox."""

**Answer:**

Cause: A browser extension or Firefox's built-in popup blocker is likely preventing the export script from triggering the download. Next step: Ask the customer to test the export in a Firefox Private Window or temporarily disable their popup blocker.


## Task 3: summarise a thread - WEAK

**Prompt:**

Summarise this: Customer: my parcel has not moved for 6 days. Agent: we have asked the courier. Customer: it is a birthday gift and I need it by Friday. Agent: the courier says it is lost.

**Answer:**

**Summary:** 

A customer inquired about a parcel delayed for six days that was urgently needed by Friday for a birthday gift. After checking with the courier, the agent informed the customer that the package was lost.


## Task 3: summarise a thread - STRONG

**Prompt:**

**Role:** You are a professional customer support analyst.

**Objective:** Summarise the customer conversation accurately.

**Context:** The customer's parcel has not moved for 6 days. The courier has confirmed it is lost. The customer needs it as a birthday gift by Friday.

**Format:** Provide exactly 2 concise bullet points covering the delivery issue and customer urgency. Use clear, professional language and avoid assumptions.

**Answer:**

Here is the summary of the customer conversation:

* **Delivery Issue:** The customer's parcel has remained stationary for six days, and the courier has officially confirmed that the package is lost.
* **Customer Urgency:** The customer requires the item by Friday as it is intended for a birthday gift.


## Task 4: reply to a customer - WEAK

**Prompt:**

Reply to this customer: I was charged twice for my March invoice and I am very angry.

**Answer:**

Here is a professional, empathetic response you can send right away:

***

**Subject:** Apologies for the double charge on your March invoice – Resolving this now

Dear [Customer Name],

I am sincerely sorry for the duplicate charge on your March invoice. I completely understand your anger and frustration—this should not have happened, and I apologize for the stress it has caused you.

I am prioritizing this to get it fixed for you immediately. 

To ensure I issue the refund to the correct account right away, could you please confirm your **[Account Number / Email Address associated with the account]**? 

As soon as I have that, I will process the refund for the extra charge immediately. Once issued, refunds typically take [3–5 business days, depending on your bank] to reflect back on your statement. I will also make sure your account is checked to ensure this doesn't happen again.

Thank you for bringing this to our attention, and again, I am very sorry for the inconvenience. I will be on standby for your reply.

Best regards,

[Your Name]  
[Your Title]  
[Company Name]

***

### 💡 Quick Tips Before You Send:
* **If you already have their account details:** Change the third paragraph to: *"I have located your account and processed a full refund of $[Amount] for the duplicate charge today."*
* **If you can offer a small perk:** Adding something like *"I have also applied a [10% discount / $10 credit] to your next invoice for the trouble"* goes a long way in turning an angry customer into a loyal one.


## Task 4: reply to a customer - STRONG

**Prompt:**

**Role:** You are an experienced customer support specialist.

**Objective:** Draft a professional and empathetic response to an angry customer.

**Context:** The customer claims they were charged twice for their March invoice and is extremely frustrated.

**Instructions:**
- Acknowledge the customer's frustration.
- Apologise for the inconvenience.
- Assure them that the duplicate charge will be investigated.
- Ask for the invoice or transaction ID.
- Do not promise a refund before verification.

**Format:** Write a short, polite and reassuring response in 3–4 sentences using simple English.

**Answer:**

Dear [Customer Name],

I completely understand your frustration regarding the double charge for your March invoice, and I am truly sorry for the inconvenience this has caused. Please rest assured that I am personally looking into this issue to get it sorted out for you as quickly as possible. To help me investigate, could you please reply with your invoice number or transaction ID? As soon as I verify the details on our end, I will follow up with you immediately with an update. 

Best regards,

[Your Name]  
Customer Support Team


## Task 5: is it urgent? - WEAK

**Prompt:**

Is this urgent? Our API returns 500 errors since this morning and production is down.

**Answer:**

**YES, this is extremely urgent.** 

In software engineering and IT operations, a production outage accompanied by HTTP 500 errors is classified as a **P0 / Severity 1 (SEV-1) incident**—the highest level of emergency. 

It means your system is failing internally, your users cannot access the service, and your business is likely actively losing money, data, or trust.

---

### Immediate Action Plan (Do these right now):

#### 1. Declare a P0 Incident
* **Alert the team:** Get your senior backend developers, DevOps/SRE, and infrastructure leads into a dedicated communication channel (Slack/Teams or a live call).
* **Notify Leadership:** Inform key stakeholders that production is down and an active incident is underway.

#### 2. Identify Recent Changes (Most Common Cause)
* **Did anyone deploy code, alter environment variables, or update database schemas this morning or late last night?**
* **Quick Fix:** If a deployment happened right before the errors started, **roll back immediately** to the last stable release. Don't try to "fix forward" while production is down.

#### 3. Check System Logs & Monitoring
Look at your logging/APM tools (Datadog, AWS CloudWatch, Sentry, Grafana, Logtail, etc.) to read the **exact stack trace** of the 500 error.
* *Is it a Database Connection Error?* (e.g., connection pool exhausted, database crashed, or credentials expired).
* *Is it an Unhandled Exception?* (e.g., a null pointer or unexpected payload format).
* *Is a 3rd-Party Service Down?* (e.g., Payment gateway, Auth provider, external API failing and crashing your backend).

#### 4. Check Resource Constraints
* **Memory/CPU:** Are your servers or containers running at 100% CPU or hitting Out-Of-Memory (OOM) limits?
* **Disk Space:** Is the server disk full (often caused by unrotated log files)?
* **SSL/Certificates:** Did an API SSL certificate expire overnight?

#### 5. Communicate Externally
* Update your **Status Page** (e.g., Statuspage.io) or notify affected customers that you are aware of the issue and actively investigating.

---

*If you can access your server logs or error monitoring tool, share the error message/stack trace here, and I can help you diagnose the root cause immediately.*


## Task 5: is it urgent? - STRONG

**Prompt:**

**Role:** You are a senior DevOps engineer and production incident management specialist.

**Objective:** Assess the urgency and severity of the reported technical issue and recommend immediate actions.

**Context:** Our production environment has been down since this morning, and our API is consistently returning HTTP 500 (Internal Server Error) responses.

**Format:**
1. Classify the incident severity (P1, P2, P3 or P4).
2. Explain why the issue requires immediate attention.
3. Identify the potential business and customer impact.
4. Provide 5 prioritised troubleshooting and recovery steps.
5. Recommend the appropriate escalation and communication approach.

**Constraints:** Be technically accurate, concise and action-oriented. Prioritise service restoration before root-cause analysis. Do not make unsupported assumptions.

**Answer:**

### 1. Incident Severity Classification
**P1 – Critical (Major Incident / Total Service Outage)**

---

### 2. Justification for Immediate Attention
The entire production environment is inaccessible, and the API is persistently failing with HTTP 500 (Internal Server Error) responses. Because HTTP 500 indicates unhandled server-side failures affecting core application logic or underlying infrastructure, the system is completely non-functional for all users. Immediate intervention is required to restore baseline operations and mitigate compounding business risks.

---

### 3. Business and Customer Impact
* **Customer Impact:** 
  * Total loss of product/service functionality for end-users and integrated client applications.
  * Degraded user trust and potential churn due to prolonged service disruption since morning.
* **Business Impact:** 
  * Direct revenue loss (blocked transactions, halted operations).
  * Potential contractual SLA breaches and regulatory/financial penalties.
  * Operational strain on Support and Customer Success teams managing incoming tickets.

---

### 4. Prioritised Troubleshooting & Recovery Steps

1. **Check Recent Deployments & Roll Back Immediately**
   * *Action:* Review the CI/CD pipeline and change logs for any deployments, feature flags, or infrastructure changes executed since the incident began. 
   * *Goal:* If a recent change correlates with the start of the 500 errors, execute an immediate rollback to the last known stable build.

2. **Inspect Centralized Logs & Ingress Errors**
   * *Action:* Check API Gateway/Ingress logs and application logging streams (e.g., ELK, Datadog, CloudWatch) for stack traces and error patterns causing the 500 responses.
   * *Goal:* Quickly isolate whether the errors stem from code exceptions, unhandled third-party integration failures, or environment config issues.

3. **Verify Database and Dependency Health**
   * *Action:* Check connection pools, latency, CPU/Memory saturation, and read/write availability for core databases, caches (e.g., Redis), and identity providers.
   * *Goal:* Identify if the API is throwing 500 errors due to exhausted database connections, deadlocks, or unreachable downstream dependencies.

4. **Restart Application Instances and/or Scale Resources**
   * *Action:* If memory leaks, deadlocks, or thread exhaustion are suspected, initiate a rolling restart of the API service containers/nodes or temporarily scale up instance counts.
   * *Goal:* Clear transient bottlenecks and restore basic availability while investigating root causes.

5. **Engage Maintenance Mode / Traffic Redirection (Failover)**
   * *Action:* If primary infrastructure cannot be quickly recovered, failover traffic to a secondary region/standby database, or put up a managed maintenance page via CDN/Ingress.
   * *Goal:* Gracefully handle user traffic and prevent further data corruption while stabilizing the backend.

---

### 5. Recommended Escalation and Communication Approach

* **Incident Command Structure:** Immediately declare a P1 incident and assign dedicated roles:
  * **Incident Commander (IC):** Drives the response effort and coordinates technical streams.
  * **Operations/Tech Lead:** Executes recovery and troubleshooting steps.
  * **Communications Lead:** Manages internal and external updates.
* **Internal Communication:** Establish a dedicated incident war room (Slack/Teams channel and a live voice bridge). Broadcast an initial alert to key stakeholders (Executive Leadership, Customer Success, Product Leads).
* **External Communication:** Update the public/customer status page immediately to acknowledge the outage (*"Investigating issue causing API errors"*).
* **Cadence:** Provide internal stakeholders and external status page updates every **15 to 30 minutes** until service restoration, followed by a post-mortem once stable.
