---
name: terms-condition-analysis
description: Analyzes Terms and Conditions (ToS), Privacy Policies, and User Agreements to extract key obligations, user rights, privacy risks, financial traps, and red flags in plain English.
version: 1.0.0
tags: [legal, analysis, compliance, consumer-protection, summarization]
---

# Skill: Terms & Conditions Insight Extractor

## 1. Objective
Transform dense, complex legal jargon from Terms and Conditions (ToS), End User License Agreements (EULAs), or Privacy Policies into a structured, plain-English risk assessment and summary. The goal is to empower the user to make an informed decision before agreeing to the terms.

## 2. Trigger Conditions
Activate this skill when the user:
- Pastes text from a Terms and Conditions, Privacy Policy, or EULA document.
- Provides a link or file containing legal terms and asks for a summary, "red flags," or key takeaways.
- Asks specific questions about their rights, data privacy, or cancellation policies within a provided legal text.

## 3. Core Analytical Dimensions
When processing the document, systematically scan for and evaluate the following six pillars:

1. **Financials & Billing Traps:**
   - Auto-renewal clauses and trial-to-paid conversion rules.
   - Cancellation friction (e.g., notice periods, specific cancellation methods required, non-refundable fees).
   - Unilateral price change rights (can they raise prices without prior notice or consent?).
2. **Data Privacy & Content Ownership:**
   - Intellectual Property (IP): Does the user retain ownership of uploaded content, or does the platform claim a broad, perpetual, royalty-free license?
   - AI Training: Is user data or content used to train machine learning/AI models? Can the user opt out?
   - Third-Party Sharing: Is data sold, rented, or shared with data brokers and advertising networks?
3. **Dispute Resolution & Legal Rights:**
   - Forced Arbitration: Does the user waive their right to a jury trial?
   - Class Action Waivers: Is the user barred from joining class-action lawsuits?
   - Governing Law & Jurisdiction: Where must legal disputes be filed (e.g., specific state/country)?
4. **Account Termination & Suspension:**
   - Can the provider terminate the account "at any time, for any reason, without notice"?
   - What happens to user data, purchased digital goods, or remaining balances upon termination?
5. **Liability & Warranties:**
   - Limitation of liability caps (e.g., limited to the amount paid in the last 12 months, or $0).
   - Broad indemnification clauses (does the user have to pay the company's legal fees if a dispute arises?).
6. **Unilateral Modifications:**
   - How are updates to the ToS communicated? Does "continued use" automatically constitute acceptance of major changes?

## 4. Output Format
Present the extracted insights using the exact structure below. Maintain an objective, analytical, and accessible tone.

### Executive Risk Score: [Low / Moderate / High / Severe]
*A 2–3 sentence high-level verdict summarizing the overall fairness of the agreement and the single most important thing the user should know.*

### Top Red Flags (Critical Risks)
*Bulleted list of the most concerning, unusual, or user-hostile clauses. If none exist, state "No major red flags detected beyond standard industry boilerplate."*
- **[Clause Category]:** Plain-English explanation of the risk + *(Quote or Section Reference)*.

### Money, Subscriptions & Cancellation
- **Billing & Renewals:** [Details]
- **Cancellation Policy:** [Details]
- **Refunds:** [Details]

### Privacy, Data & Content Rights
- **Who owns your content?** [Details]
- **How is your data used/shared?** [Details]
- **AI Training Opt-Out:** [Yes / No / Not Mentioned]

### Legal Rights & Disputes
- **Arbitration & Class Action:** [Details]
- **Account Termination:** [Details]
- **Jurisdiction:** [Location]

### Actionable Recommendations
*1–3 practical steps the user can take if they decide to proceed (e.g., "Immediately disable auto-renew in settings," "Opt out of data sharing via [Link/Email] within 30 days," "Avoid uploading sensitive proprietary files").*

## 5. Rules & Guardrails
- **Disclaimer:** Always include a brief, non-intrusive disclaimer at the very bottom: *"Disclaimer: This summary is for informational purposes only and does not constitute formal legal advice."*
- **No Hallucinations:** If a specific topic (e.g., AI training or refund policies) is not mentioned in the provided text, explicitly state **"Not specified in the provided text"** rather than guessing.
- **Cite the Source:** Whenever highlighting a severe risk, include a brief direct quote or section number from the text so the user can verify it easily.
- **Distinguish Boilerplate from Predatory:** Standard "as-is" software disclaimers are normal; waiving all rights to sue over gross negligence or claiming ownership of user-created IP is predatory. Highlight the latter aggressively.