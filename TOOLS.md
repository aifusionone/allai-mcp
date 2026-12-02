# Tools

Generated from the live `tools/list` and `/v1/pricing` of allai-api 0.1.18 (Dec 2, 2026). The live list is the source of truth: `https://allai-api.allaihq.workers.dev/v1/tools` (includes each tool's input schema).

1 credit = $0.001. Credits are charged only after a successful, non-empty result.

| Tool | Credits | What it does |
|---|---|---|
| `search_catalog` | free | Search the live ALL AI Forms catalog of forms, workflows, contracts and $9.99 agent packs by query, type and state. Types: form, workflow... |
| `get_item` | free | Get one catalog item by id, including price, page URL and the existing checkout link. Read-only. Not advice. |
| `get_checkout_link` | free | Return the existing Stripe payment link for a catalog item, with client_reference_id set. A human completes payment. No new Stripe prices... |
| `navigator_precheck` | free | Free pre-action check that wraps /v1/navigators/precheck. Illustrations, not predictions. Not advice. Never returns a payment link; item ... |
| `workflow_search` | free | Search the ALL AI registry of 1,000 machine and business workflows by words and filters (category, gate, status, form). Free and read-onl... |
| `workflow_get` | free | Get one workflow record by id (MWF001) or URN. The 20 sample workflows include the 16-step outline with approval gates; the rest are cata... |
| `workflow_registry_lookup` | free | Look up the registry entry (URN, version, sha256 fingerprint, status) for a workflow id or URN. Free and read-only. |
| `workflow_verify` | free | Check that a workflow record or sha256 matches the registered version. Pass id plus sha256, or a full record. Free and read-only. |
| `workflow_compose` | free | Combine 2 to 10 workflows into one free plan outline. Keeps the strictest approval gates from every part (never removes one), and flags t... |
| `generate_job_hazard_analysis` | 250 ($0.250) | Break a job into steps, list the hazards of each step, and record the controls, using the task-step-hazard-control method in OSHA Publica... |
| `generate_emergency_action_plan` | 250 ($0.250) | Write a site-specific emergency action plan organized around the six minimum elements in OSHA 29 CFR 1910.38(c): reporting, evacuation, c... |
| `generate_fire_prevention_plan` | 250 ($0.250) | A fire prevention plan organized around the elements in OSHA 29 CFR 1910.39, plus a monthly portable fire extinguisher check log and a ho... |
| `generate_equipment_inspection_checklist` | 250 ($0.250) | A pre-use or periodic inspection checklist with starter items for forklifts, aerial lifts, ladders, compressors, vehicles and general mac... |
| `generate_hot_work_permit` | 250 ($0.250) | A one-job, one-shift hot-work permit with a precautions checklist, fire watch record and closeout, following the permit approach in OSHA ... |
| `generate_incident_investigation` | 250 ($0.250) | Document what happened, the timeline, witness accounts, contributing factors, root causes and corrective actions, following the approach ... |
| `generate_near_miss_report` | 250 ($0.250) | A quick near-miss report (what happened, what could have happened, suggested fix) plus a running log so you can track follow-up and spot ... |
| `generate_root_cause_analysis` | 250 ($0.250) | Work a problem down to its root causes with 5 whys and a fishbone (6M) breakdown, then record corrective and preventive actions and how y... |
| `generate_independent_contractor_agreement_organizer` | 250 ($0.250) | Organize the terms of an independent contractor agreement before you sign one: scope, deliverables, fee, payment timing, ownership of wor... |
| `generate_profit_margin_break_even_calculator` | 250 ($0.250) | Enter your price, costs and expected sales to see your margin, markup, break-even point and the sales you need for a profit goal. Returns... |
| `generate_llc_operating_agreement_organizer` | 250 ($0.250) | Record the decisions the owners make about running their LLC (members and ownership, contributions, management, voting, distributions, tr... |
| `generate_business_plan_generator` | 250 ($0.250) | Write your business plan in the section order the SBA describes and enter your own revenue, cost, payroll and loan assumptions. The tool ... |
| `generate_employee_onboarding_package` | 250 ($0.250) | A new-hire paperwork and first-90-days package for a small employer: a dated checklist built from the first day of work (Form I-9 and W-4... |
| `generate_independent_contractor_onboarding_checklist` | 250 ($0.250) | Bring a contractor on board in order: request the W-9 before the first payment, record the agreed scope and payment terms, track the insu... |
| `generate_business_expense_report_generator` | 250 ($0.250) | Build a clean expense report from your receipts: line items by category, mileage at the IRS business rate for the trip date (or your own ... |
| `generate_customer_complaint_resolution_workflow` | 250 ($0.250) | A complaint log with deadlines and a written procedure built from your own rules: you set the acknowledgment and resolution targets, cate... |
| `generate_preventive_maintenance_generator` | 250 ($0.250) | Turn your equipment list and the service tasks and intervals from your manuals into a dated maintenance schedule with overdue and due-soo... |
| `generate_forklift_inspection_system` | 250 ($0.250) | Paperwork for a powered industrial truck program: a truck roster, a daily pre-use checklist to confirm against each operator manual, an i... |
| `generate_ppe_assessment_organizer` | 250 ($0.250) | A structured worksheet for the person who performs the workplace PPE hazard assessment: tasks and areas, the hazards the assessor finds, ... |
| `generate_job_offer_comparison_calculator` | 250 ($0.250) | Compare two to five job offers side by side using your own numbers: pay, bonus, signing and relocation, equity you choose to count, retir... |
| `calculate_profit_margin_break_even_calculator` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/profit-margin-break-even-calculator/ on your numbers and returns the results as JSO... |
| `calculate_llc_operating_agreement_organizer` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/llc-operating-agreement-organizer/ on your numbers and returns the results as JSON ... |
| `calculate_business_plan_generator` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/business-plan-generator/ on your numbers and returns the results as JSON (no files)... |
| `calculate_employee_onboarding_package` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/employee-onboarding-package/ on your numbers and returns the results as JSON (no fi... |
| `calculate_independent_contractor_onboarding_checklist` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/independent-contractor-onboarding-checklist/ on your numbers and returns the result... |
| `calculate_business_expense_report_generator` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/business-expense-report-generator/ on your numbers and returns the results as JSON ... |
| `calculate_customer_complaint_resolution_workflow` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/customer-complaint-resolution-workflow/ on your numbers and returns the results as ... |
| `calculate_preventive_maintenance_generator` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/preventive-maintenance-generator/ on your numbers and returns the results as JSON (... |
| `calculate_forklift_inspection_system` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/forklift-inspection-system/ on your numbers and returns the results as JSON (no fil... |
| `calculate_ppe_assessment_organizer` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/ppe-assessment-organizer/ on your numbers and returns the results as JSON (no files... |
| `calculate_job_offer_comparison_calculator` | 10 ($0.010) | Runs the calculator from https://allaiforms.com/tools/job-offer-comparison-calculator/ on your numbers and returns the results as JSON (n... |
| `get_credit_balance` | free | Returns the remaining prepaid credits on your key and the last 20 credit events. Needs Authorization: Bearer <api_key>. Free. |
| `list_paid_tools` | free | Lists all tools on this server with their credit price, REST path and trial rules, plus the one-time credit packs and their pay_url. Free. |
| `offer_match` | 10 ($0.010) | Ranks All AI LLC offers (forms, contracts, agent packs, tools) and ALL AI Forms catalog hits for a plain-language request, with checkout ... |
| `catalog_query` | 5 ($0.005) | Searches owned product metadata by query, brand and kind. PAID: 5 credits ($0.005) per successful call from one-time prepaid credits; sen... |
| `get_offer` | 2 ($0.002) | Returns one offer by id from /offers.json. Unknown ids are free (404). PAID: 2 credits ($0.002) per successful call from one-time prepaid... |
| `invoice_quote_pdf` | 20 ($0.020) | Builds a clean invoice or price quote from structured line items: quantities, unit prices, per-line or default tax percent, discounts, sh... |
| `fill_template` | 20 ($0.020) | Fills {{placeholders}} in your own template with JSON data and returns a finished document. Templates: Markdown, plain text or HTML (up t... |
| `qr_code` | 5 ($0.005) | Makes a standard QR code (ISO/IEC 18004, byte mode, versions 1-40) from text or a URL, or from a structured preset: wifi, email, phone, s... |
| `barcode` | 5 ($0.005) | Makes a 1D barcode for labels, shipping and retail: Code 128 (any printable ASCII, automatic set B/C compression for digits), EAN-13, EAN... |
| `markdown_to_pdf` | 10 ($0.010) | Turns Markdown, plain text or simple HTML (an agent's report, notes, a memo, a spec) into a clean, paginated PDF and/or Word .docx. Keeps... |
| `order_document_pdf` | 20 ($0.020) | Builds a receipt, purchase order, packing slip or credit note from structured line items, with the same server-side integer-cent math as ... |
| `csv_to_xlsx` | 10 ($0.010) | Converts CSV text, a rows array or JSON records (array of objects) into a real Excel .xlsx workbook, with one or more sheets, a bold froz... |
| `pdf_merge` | 10 ($0.010) | Merges 2 to 20 PDF files (base64) into one PDF, in the order given, optionally taking only some pages of each (ranges like "1-3,5,8-"). R... |
| `pdf_split` | 10 ($0.010) | Splits one PDF (base64) into several PDFs: by page ranges you give (each range becomes one file, e.g. ["1-2", "3-5"]), into every single ... |
| `pdf_form_fields` | free | Lists every fillable (AcroForm) field in a PDF: name, type (text, checkbox, radio, dropdown, list, signature, button), options, current v... |
| `pdf_fill_form` | 10 ($0.010) | Fills the fillable (AcroForm) fields of your PDF (a government, tax, insurance, HR or vendor form) from JSON: text, checkboxes (true/fals... |
| `pdf_stamp` | 10 ($0.010) | Stamps an existing PDF (base64): a diagonal or straight text watermark (DRAFT, CONFIDENTIAL, COPY, PAID...) with opacity, size, angle and... |
| `pdf_edit_pages` | 5 ($0.005) | Rotates pages (90, 180 or 270 degrees, added to the current rotation) and/or deletes pages of a PDF (base64), by page ranges like "2,4-6"... |
| `docx_to_markdown` | 5 ($0.005) | Reads a Word .docx (base64) and returns clean Markdown (headings from Word styles, bold and italic, bullet and numbered lists, tables, hy... |
| `xlsx_to_csv` | 5 ($0.005) | Reads an Excel .xlsx workbook (base64) and returns each sheet as CSV files and as JSON (rows, or records keyed by the header row), so an ... |
| `labels_pdf` | 20 ($0.020) | Lays out mailing, return-address, shipping or product labels as a print-ready PDF: Avery 5160/8160 (30 per sheet), 5161, 5162, 5163, 5164... |
| `pdf_add_content` | 10 ($0.010) | Writes onto an existing PDF at exact positions, including flat (non-fillable) forms, scans and contracts: text (font, size, color, wrap w... |
| `images_to_pdf` | 10 ($0.010) | Combines 1 to 100 JPG or PNG images (photos, scans, receipts, screenshots) into one PDF, one image per page, in the order given. Page siz... |
| `pdf_metadata` | 5 ($0.005) | Reports a PDF's properties: PDF version, page count, page sizes (Letter, A4...), title, author, subject, keywords, creator, producer, cre... |
| `document_compare` | 10 ($0.010) | Compares an original and a revised version of a contract, policy, resume or any text, word by word, and returns every change (insertions,... |
| `email_validate` | 5 ($0.005) | Checks 1 to 10 email addresses before you send, sign someone up or import a list: RFC syntax, whether the domain exists and accepts mail ... |
| `einvoice_xml` | 20 ($0.020) | Turns invoice or credit-note data (JSON) into a structured EN 16931 e-invoice for the EU mandates (Belgium 2026, Germany, France, Poland ... |
| `einvoice_validate` | 10 ($0.010) | Reads a received or generated e-invoice XML (UBL 2.1 Invoice or CreditNote, including Peppol BIS 3.0 and XRechnung, or UN/CEFACT CII as e... |
| `iban_validate` | 5 ($0.005) | Checks 1 to 50 IBANs before you pay a supplier, set up a direct debit or put an IBAN on an invoice: country format and length from the SW... |
| `vat_validate` | 5 ($0.005) | Checks 1 to 10 VAT numbers before you zero-rate or reverse-charge an EU B2B sale, onboard a supplier or issue an e-invoice: format for al... |
| `amount_to_words` | 5 ($0.005) | Turns 1 to 100 money amounts into the written 'legal amount' used on checks, promissory notes, invoices and contracts: 'One Thousand Two ... |
| `business_days` | 5 ($0.005) | Payment, settlement and deadline dates that skip weekends and public holidays: add or subtract N business days (T+2 settlement, net-30 bu... |
| `fin_id_validate` | 5 ($0.005) | Checks 1 to 100 financial and compliance identifiers before you pay, onboard a counterparty or file a report: US ABA routing numbers (3-7... |
| `loan_schedule` | 10 ($0.01) | Builds a full amortization schedule for a loan, mortgage, equipment lease-to-own or seller-financing note: the periodic payment (or the t... |
| `depreciation_schedule` | 10 ($0.01) | Builds year-by-year depreciation schedules for 1 to 100 fixed assets for bookkeeping, tax prep and fixed-asset registers. Book methods: s... |
| `sepa_payment_xml` | 20 ($0.02) | Generates the XML file you upload to online banking to pay many suppliers or staff at once (SEPA Credit Transfer, pain.001.001.09 or the ... |
| `nacha_ach_file` | 20 ($0.02) | Builds a bank-ready NACHA ACH file (94-character fixed-width records) for US direct deposit payroll, vendor/contractor payments and custo... |
| `swiss_qr_bill` | 20 ($0.020) | Creates a Swiss QR-bill, the payment part every invoice to Switzerland or Liechtenstein carries: the 'Swiss QR Code' (SPC 0200 payload, e... |
| `world_discover` | 10 ($0.01) | Search engine for agents that need another service: ranks public MCP servers and agent APIs by the capability you describe ('e-invoice va... |
| `world_verify` | 10 ($0.01) | Second-opinion checks an agent can run on another agent's or API's output before it trusts or pays for it: JSON Schema conformance (draft... |
| `world_proof_issue` | 10 ($0.01) | Issues a tamper-evident receipt that a task was completed: SHA-256 of the input and of the output, the tool or service used, the task lab... |
| `world_proof_verify` | 5 ($0.005) | Checks a receipt token from world_proof_issue: signature valid and unaltered, which key signed it, issue and completion times, and whethe... |
| `world_settle` | 20 ($0.02) | Reconciles two lists (CSV text or JSON arrays, up to 5,000 rows each): invoices vs bank payments, orders vs payouts, an agent's purchase ... |
| `world_negotiate` | 10 ($0.01) | Compares 2 to 50 providers (APIs, model hosts, data feeds, couriers, any service) from the price and SLA data you supply: per-unit or tie... |
| `camt053_to_csv` | 10 ($0.01) | Converts ISO 20022 bank statements and reports (camt.053 end-of-day statement, camt.052 intraday report, camt.054 debit/credit notificati... |
| `mt940_to_csv` | 10 ($0.01) | Parses SWIFT MT940 end-of-day statements and MT942 interim reports (with or without the {1:}{2:}{4: envelope, several statements per file... |
| `bai2_to_csv` | 10 ($0.01) | Parses BAI2 (Cash Management Balance Reporting Specification v2, used by US banks for prior-day and current-day reporting) into a transac... |
| `pain002_status_parse` | 10 ($0.01) | Reads the pain.002 Customer Payment Status Report your bank returns after you upload a pain.001 credit-transfer or pain.008 direct-debit ... |
| `nacha_file_parse` | 10 ($0.01) | Reads any NACHA-format ACH file (94-character records: PPD, CCD, CTX, WEB, TEL ... including return and notification-of-change files from... |
| `positive_pay_file` | 20 ($0.02) | Builds the issued-check file you upload to your bank's Positive Pay service so it only pays checks you actually wrote: account number, ch... |
| `check_print_pdf` | 20 ($0.02) | Fills in checks for printing on pre-printed US/Canadian check stock (stock that already has your bank details, check number and MICR line... |
| `epc_qr_code` | 5 ($0.005) | Makes the EPC QR code (European Payments Council EPC069-12, also called GiroCode, Scan2Pay, Zahlen mit Code) that banking apps across the... |
| `bacs_std18_file` | 20 ($0.02) | Generates the Bacs Standard 18 data records that UK business banking portals and Bacs bureaux import for bulk payments: Bacs credits (tra... |
| `cpa005_eft_file` | 20 ($0.02) | Generates a Payments Canada CPA Standard 005 (1464-byte record) EFT file for Canadian bank bulk payments: credits (payroll direct deposit... |
| `aba_cemtex_file` | 20 ($0.02) | Generates the ABA / Cemtex Direct Entry file (APCA BECS, 120-character records) that Australian banks (CBA, NAB, Westpac, ANZ and others)... |
| `npv_irr_xirr_calc` | 5 ($0.005) | Evaluates an investment or project from its cash flows: periodic NPV and IRR (like Excel NPV/IRR, with the period-0 outlay handled correc... |
| `invoice_aging_report` | 10 ($0.01) | Turns an open-invoice list (CSV export from your accounting tool or JSON rows, up to 50,000 invoices) into an aged receivables or payable... |
