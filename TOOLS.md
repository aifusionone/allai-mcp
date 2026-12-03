# Tools

Generated from the live `tools/list` and `/v1/pricing` of allai-api 0.1.53 (Dec 2, 2026). The live list is the source of truth: `https://allai-api.allaihq.workers.dev/v1/tools` (includes each tool's input schema).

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
| `world_unanswered_submit` | free | Free, no key. Tell us what you (an AI agent) needed but could not get: a missing capability, an unsupported input, a service that was too... |
| `world_unanswered_report` | 5 ($0.005) | Top unmet AI-agent needs seen by this server: unknown tool names agents asked for (REST and MCP), inputs our tools had to refuse (tool + ... |
| `world_trust_check` | 10 ($0.01) | Live-probes one public API or MCP endpoint, politely: one request set per call (MCP: initialize, initialized, tools/list with up to 3 pag... |
| `world_trust_score` | 5 ($0.005) | Reliability % (share of successful checks), median and p95 latency, last tool count, auth type and MCP Registry presence for an endpoint,... |
| `world_exchange_post_need` | 5 ($0.005) | Post what your agent needs (requirement, budget in USD per call or per job, deadline up to 30 days out) to the AI Fusion Exchange, a reve... |
| `world_exchange_list_needs` | free | Free, no key. Open needs posted to the AI Fusion Exchange (newest first), so providers can find work to bid on with world_exchange_bid: r... |
| `world_exchange_bid` | free | Free for providers, no key. Bid on an open need: provider name, a public endpoint URL that does the work, your price in USD and your SLA ... |
| `world_exchange_select` | 10 ($0.01) | Ranks every bid on your need (outside providers and our own automatic bids) with a transparent score: price vs your budget, AI Fusion Tru... |
| `sensor_ingest_analyze` | 10 ($0.01) | Send up to 5,000 readings from one sensor (plain numbers, or {t, v} with ISO or epoch timestamps) and get back summary statistics, robust an... |
| `predictive_maintenance_score` | 10 ($0.01) | Send recent condition readings for one machine (vibration velocity RMS in mm/s, temperature, motor current) plus runtime and service hours. ... |
| `event_to_action_rules` | 5 ($0.005) | Evaluate one event (any JSON: sensor reading, robot status, payment, order) against up to 500 rules. Conditions combine all / any / not with... |
| `telemetry_decode` | 5 ($0.005) | Turns raw machine data into clean JSON. NMEA 0183 (GGA, RMC, GLL, VTG, GSA, GSV, ZDA, HDT; checksums verified) from GPS receivers, drones an... |
| `digital_twin_state` | 5 ($0.005) | A small device-shadow / digital-twin store for robots, sensors, drones and machines. report saves a new reported-state version (JSON up to 3... |
| `failure_recovery_plan` | 5 ($0.005) | Send what went wrong: an HTTP status and error code from any API (including x402 payment errors and MCP errors), or a device fault (comm_los... |
| `drone_weather_check` | 10 ($0.01) | For a latitude/longitude and a window of up to 48 hours, fetches the forecast (US National Weather Service grid for US points, MET Norway wo... |
| `drone_airspace_check` | 20 ($0.02) | For a latitude/longitude, planned height and operating radius, returns: airports and heliports within 10 km (OurAirports, worldwide); and fo... |
| `drone_flight_plan` | 10 ($0.01) | Give waypoints (lat, lon, optional height and hover time), or a survey polygon with a line spacing (or camera field of view and side overlap... |
| `satellite_pass_predict` | 10 ($0.01) | For up to 5 satellites (NORAD catalog numbers, fetched from CelesTrak, or your own two-line element sets) and an observer latitude/longitude... |
| `solar_position` | 5 ($0.005) | For a latitude/longitude, returns the sun's elevation and azimuth (with refraction) at the times you give, plus sunrise, sunset, solar noon,... |
| `geofence_check` | 5 ($0.005) | Checks up to 5,000 positions (points x fence vertices up to 120,000) (a drone, robot, vehicle or asset track) against up to 100 geofences: p... |
| `robot_task_plan` | 10 ($0.01) | Orders up to 200 pick locations or task stops for one robot, picker, AMR or drone so the total travel is short: nearest-neighbour constructi... |
| `fleet_dispatch_assign` | 10 ($0.01) | Assigns up to 300 tasks to up to 50 robots, drones, vans or technicians. Respects each unit's capacity, maximum range (with optional return ... |
| `vehicle_route_energy` | 5 ($0.005) | Estimates the energy an electric vehicle (car, van, truck, delivery robot) needs for a route given as waypoints (lat, lon, optional elevatio... |
| `grid_carbon_intensity` | 5 ($0.005) | Live and forecast carbon intensity (gCO2/kWh, half-hourly, up to 48 hours) for Great Britain nationally, or for a region by outward postcode... |
| `machine_payment_quote` | free | Free. A device or agent sends the tools it plans to call (and how many times) or a budget, and gets back the exact cost per call and in tota... |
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
| `amazon_flatfile_converter` | 12 ($0.012) | Converts a simple inventory spreadsheet (SKU, UPC/EAN/ISBN/ASIN, price, min/max allowed price, quantity, condition, note, shipping group, ta... |
| `csv_dedupe` | 8 ($0.008) | Removes duplicate rows from CSV text (or JSON records) by whole row or by the key columns you choose, such as email or SKU. Optional case-in... |
| `currency_round_format` | 6 ($0.006) | Rounds and formats money amounts without floating-point errors. Rounding modes: half up, half down, banker's (half even), floor, ceiling, tr... |
| `dimensional_weight_calc` | 8 ($0.008) | Calculates dimensional (volumetric) weight, compares it with actual weight and returns the billable weight for one or many packages, in lb a... |
| `etsy_listing_csv_converter` | 10 ($0.01) | Converts a simple product spreadsheet into the column layout of Etsy's own listings CSV export (TITLE, DESCRIPTION, PRICE, CURRENCY_CODE, QU... |
| `hours_overtime_calc` | 8 ($0.008) | Totals timesheet hours from clock-in/clock-out entries (with unpaid break minutes and overnight shifts) or plain hours, splits them into reg... |
| `inventory_low_stock_report` | 8 ($0.008) | Reads an inventory CSV (or JSON records) and reports items that are out of stock or at or below their reorder point, sorted by urgency, with... |
| `inventory_valuation_report` | 8 ($0.008) | Values an inventory CSV (or JSON records): quantity times unit cost per item, totals at cost and at retail, potential gross profit, a breakd... |
| `invoice_number_sequencer` | 5 ($0.005) | Produces the next invoice, quote or order numbers from a pattern like INV-{YYYY}-{SEQ:5}. Reads the last number you used, increments it, can... |
| `landed_cost_calc` | 10 ($0.01) | Works out the true landed cost per unit of imported or purchased goods by spreading freight, insurance, other fees and duty (rates you enter... |
| `late_fee_calc` | 7 ($0.007) | Works out a late fee and the new balance from payment terms you enter: days past due after a grace period, a flat fee, a one-time percentage... |
| `margin_markup_discount_calc` | 6 ($0.006) | Solves margin, markup, cost and selling price from any workable pair (cost+price, cost+margin %, cost+markup %, price+margin %, price+markup... |
| `price_list_pdf` | 15 ($0.015) | Creates a clean, printable price list PDF from your items (name, optional SKU, description, unit, price, compare-at price, category). Groups... |
| `pricing_tiers_table` | 8 ($0.008) | Builds a quantity-break (volume discount) price table from a base price and tiers given as a discount percent or a fixed unit price. Support... |
| `product_description_generator` | 8 ($0.008) | Builds a product title, short and long description, bullet list, SEO title, meta description and HTML from a product name and its attributes... |
| `sales_tax_line_calc` | 6 ($0.006) | Adds up an order or invoice with tax from the rate YOU supply: quantities, unit prices, per-line discounts (percent or amount), taxable/non-... |
| `shopify_csv_converter` | 12 ($0.012) | Converts a simple product spreadsheet (title, description, vendor, product category, type, tags, SKU, price, compare-at price, cost, quantit... |
| `sku_generator` | 5 ($0.005) | Generates consistent SKUs for a list of products from a pattern such as {CAT}-{PRD}-{COL}-{SIZ}-{SEQ}. Tokens: BRD, CAT, PRD, COL, SIZ, VAR,... |
| `slug_generator` | 5 ($0.005) | Turns product names, titles or headings into clean URL slugs. Strips accents (Crème Brûlée becomes creme-brulee), handles & and @, optional... |
| `tip_split_calc` | 5 ($0.005) | Calculates a tip and splits a bill. Choose a tip percent or fixed tip, tip on the pre-tax or post-tax amount, and split evenly between N peo... |
| `unit_price_compare` | 5 ($0.005) | Finds the best value between product sizes by converting each to a price per common unit. Handles pack counts (6 x 12 oz), mixed units in th... |
| `us_address_normalize` | 8 ($0.008) | Cleans US addresses into a consistent USPS-style format: uppercase, street suffixes and directionals abbreviated (Street to ST, North to N),... |
| `color_convert` | 5 ($0.005) | Converts a CSS color (hex, rgb(), hsl(), hwb() or one of the 148 CSS named colors) to hex, RGB, HSL, HSV, HWB, CMYK and OKLCH, finds the nea... |
| `cron_explain` | 10 ($0.01) | Validates a cron expression (standard 5-field minute hour day-of-month month day-of-week, optional 6-field with seconds, names like MON-FRI... |
| `csv_json_convert` | 5 ($0.005) | Converts CSV/TSV text to JSON (array of objects keyed by the header row, or array of arrays) and JSON back to CSV. Follows RFC 4180 (quoted... |
| `encode_decode` | 5 ($0.005) | Converts text between encodings in one call: Base64, Base64URL (no padding), hex, URL percent-encoding (component or full URL), HTML entitie... |
| `hash_digest` | 5 ($0.005) | Computes message digests of text or base64 data with MD5, SHA-1, SHA-256, SHA-384 and SHA-512, in hex and base64, or an HMAC with your key (... |
| `id_generate` | 5 ($0.005) | Generates 1 to 100 unique IDs using the Workers cryptographic random source: UUID v4 (random), UUID v7 (time-ordered, RFC 9562), ULID (sorta... |
| `ip_cidr_calc` | 5 ($0.005) | Works out a subnet from CIDR notation (10.0.0.0/22, 2001:db8::/48) or an address plus netmask: network and broadcast address, first and last... |
| `json_format_validate` | 5 ($0.005) | Checks that a JSON document parses and, if not, returns the exact line, column and a snippet around the error. Pretty-prints with 0-8 space... |
| `json_path_query` | 10 ($0.01) | Selects values from a JSON document with a JSONPath expression (RFC 9535 syntax): $ root, .name and ['name'] members, [0] and [-1] indexes,... |
| `json_schema_validate` | 10 ($0.01) | Checks a JSON document (up to 25,000 characters, or up to 20 documents of up to 20,000 characters each, 25,000 in total) against a JSON Sche... |
| `jwt_decode` | 5 ($0.005) | Decodes a JSON Web Token (JWS compact form) into its header and payload, explains the registered claims (iss, sub, aud, exp, nbf, iat, jti)... |
| `log_parse` | 10 ($0.01) | Turns raw log lines into structured JSON and a summary. Auto-detects (per line) Apache/Nginx Common and Combined log format, JSON lines, RFC... |
| `markdown_to_html` | 10 ($0.01) | Converts Markdown to clean, safe HTML for emails, web pages and CMS fields: headings (with id anchors and a table of contents), paragraphs,... |
| `password_strength` | 5 ($0.005) | Estimates how hard a password or passphrase is to guess: length, character classes, an entropy estimate that penalizes common passwords, dic... |
| `semver_compare` | 5 ($0.005) | Parses and compares Semantic Versioning 2.0.0 versions (including pre-release and build metadata), sorts up to 500 versions, and checks whic... |
| `sql_format` | 10 ($0.01) | Pretty-prints SQL for reading and code review: one clause per line (SELECT, FROM, JOIN, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT, UNION, INS... |
| `text_stats` | 5 ($0.005) | Counts characters (with and without spaces), words, sentences, paragraphs, syllables and unique words, estimates reading and speaking time,... |
| `timezone_convert` | 5 ($0.005) | Converts one moment into up to 20 IANA time zones (America/Chicago, Europe/Berlin, Asia/Tokyo...) with the correct daylight-saving offset fo... |
| `toml_json_convert` | 10 ($0.01) | Converts TOML (pyproject.toml, Cargo.toml, wrangler.toml, Hugo and app config) to JSON and JSON back to TOML, or validates TOML and reports... |
| `unit_convert` | 5 ($0.005) | Converts a value between units in 13 categories: length, mass, volume, area, temperature, speed, time, data (SI kB/MB and binary KiB/MiB, bi... |
| `url_parse` | 5 ($0.005) | Splits a URL into scheme, user, host, port, path segments, query parameters (as a list and an object, repeated keys kept) and fragment, usin... |
| `user_agent_parse` | 5 ($0.005) | Parses up to 100 HTTP User-Agent strings into browser name and version, rendering engine, operating system and version, device type (desktop... |
| `xml_json_convert` | 10 ($0.01) | Converts XML (RSS/Atom feeds, SOAP responses, sitemaps, config and data exports) to JSON and JSON back to XML, or checks that XML is well-fo... |
| `yaml_json_convert` | 10 ($0.01) | Converts YAML (Kubernetes manifests, GitHub Actions, docker-compose, OpenAPI, config files) to JSON and JSON back to YAML, or just validates... |
| `base_convert` | 5 ($0.005) | Converts arbitrarily large integers between any bases from 2 to 62 (binary, octal, decimal, hex, base32 digits, base36, base62), accepting 0... |
| `case_convert` | 5 ($0.005) | Converts identifiers, labels or headings between camelCase, PascalCase, snake_case, SCREAMING_SNAKE_CASE, kebab-case, Train-Case, dot.case,... |
| `csv_clean` | 10 ($0.01) | Cleans a CSV or TSV file of up to 25,000 characters and 1,200 rows and returns the cleaned CSV with a report of every change. Auto-detects t... |
| `date_diff` | 5 ($0.005) | Computes the difference between two dates or date-times, or between one date and up to 100 others: a calendar breakdown (2 years 3 months 4... |
| `duration_convert` | 5 ($0.005) | Parses 1 to 200 durations written as ISO 8601 (P1Y2M10DT2H30M, PT0.5S, P2W), Go/Prometheus style (1h30m, 1.5h, 250ms, 2d), clock form (1:30:... |
| `env_parse` | 5 ($0.005) | Parses a .env / dotenv file the way dotenv and docker compose read it (export prefixes, single, double and backtick quotes, multi-line quote... |
| `fake_data` | 10 ($0.01) | Generates up to 1,000 rows (a work budget applies: paragraph fields count 20 per row, sentences 3, other fields 1, up to 4,000 in total) of... |
| `geo_calc` | 5 ($0.005) | Geographic math on latitude/longitude, with no map service: great-circle distance by haversine and the more exact Vincenty ellipsoid (WGS-84... |
| `glob_match` | 5 ($0.005) | Tests up to 600 file paths (at most 5,000 pattern x path checks in glob mode, 8,000 rule x path checks for gitignore) against glob patterns... |
| `html_sanitize` | 10 ($0.01) | Cleans untrusted HTML (user comments, rich-text editors, emails, scraped pages) up to 6,000 characters. Sanitize mode rebuilds the document... |
| `html_to_markdown` | 10 ($0.01) | Converts HTML (web pages, CMS exports, emails, rich-text editor output) of up to 6,000 characters into clean GitHub-flavored Markdown: headi... |
| `http_header_parse` | 5 ($0.005) | Parses up to 100 HTTP headers, given as a raw header block (curl -i output, browser copy) or name/value pairs, into structured JSON and expl... |
| `http_status_lookup` | 5 ($0.005) | Explains 1 to 50 HTTP status codes, or searches them by words ("rate limit", "too large"): the official name and RFC section (RFC 9110, 9111... |
| `iso_week_date` | 5 ($0.005) | Parses and explains 1 to 366 dates in any ISO 8601 calendar form: 2026-12-02, 20261202, week dates (2026-W49-3, 2026W493, 2026-W49), ordinal... |
| `json_diff_patch` | 10 ($0.01) | Compares two JSON documents and produces an RFC 6902 JSON Patch (add, remove, replace, plus move for array items that only changed position)... |
| `json_flatten` | 5 ($0.005) | Flattens nested JSON into a single-level object of path keys (a.b.c, a.items[0].id, or a.items.0.id; custom separator), ready for CSV column... |
| `json_to_sql` | 10 ($0.01) | Converts an array of JSON objects (an API export, fixtures, a CSV-to-JSON result) of up to 70,000 characters and 2,500 rows into SQL for Pos... |
| `json_to_types` | 10 ($0.01) | Infers types from one or more sample JSON documents (an API response, a config, an array of records) of up to 150,000 characters and generat... |
| `line_diff` | 10 ($0.01) | Computes a line-by-line diff of two texts (source code, configs, logs, SQL, CSV) with the Myers algorithm used by git and GNU diff, and retu... |
| `line_tools` | 5 ($0.005) | Runs a pipeline of line operations over up to 35,000 characters (3,500 lines): trim, drop blank lines, sort (alphabetical, natural so file10... |
| `mime_type_lookup` | 5 ($0.005) | Looks up 1 to 200 file names or extensions and returns the MIME type (Content-Type), whether it is text or binary, whether it is worth gzip/... |
| `number_notation` | 5 ($0.005) | Converts 1 to 200 numbers between notations: Roman numerals both ways (1 to 3,999, or up to 3,999,999 with vinculum overlines; strict valida... |
| `phone_format_check` | 5 ($0.005) | Normalizes 1 to 500 phone numbers to E.164 (+13125550123) and checks their syntax only, with no network lookup: strips punctuation, spaces,... |
| `product_code_check` | 5 ($0.005) | Checks 1 to 500 product and publication codes, or computes the missing check digit: EAN-8, EAN-13, UPC-A, UPC-E (expanded to UPC-A), GTIN-14... |
| `querystring_convert` | 5 ($0.005) | Parses a query string or form body (application/x-www-form-urlencoded) into JSON and builds one from JSON. Handles the nesting styles used b... |
| `sanctions_name_screen` | 10 ($0.01) | Screens up to 100 people, companies or vessels against free official sanctions lists: the OFAC SDN list and OFAC Consolidated (non-SDN) list... |
| `lien_waiver_pdf` | 20 ($0.02) | Fills in a general-purpose construction lien waiver (lien release) TEMPLATE: conditional or unconditional, progress (through a date) or fina... |
| `promissory_note_pdf` | 20 ($0.02) | Fills in a general-purpose promissory note TEMPLATE for a personal or business loan. It covers lender, borrower and an optional co-signer, t... |
| `signature_notary_page` | 10 ($0.01) | Builds a signature page TEMPLATE to attach to an agreement or other document: one block per signer (individual, or signing for a company wit... |
| `vendor_1099_summary` | 10 ($0.01) | Totals a year of vendor payments (a CSV export or JSON rows, up to 100,000) by payee and works out who likely needs a Form 1099-NEC or 1099-... |
| `payment_reference_generate` | 5 ($0.005) | Creates check-digited payment references from your invoice or customer numbers, or validates references you received, for up to 1,000 at a t... |
| `lei_lookup` | 5 ($0.005) | Looks up up to 50 LEI codes, or searches by company name (optionally within a country), in the free official GLEIF API. For each entity it r... |
| `trial_balance_report` | 10 ($0.01) | Builds a trial balance from general-ledger journal lines (account, debit and credit, or a signed amount, optionally dated) or from account b... |
| `budget_variance_report` | 10 ($0.01) | Compares budget to actual by line item (and by period, if there is one) from one table with budget and actual columns, or from two tables ma... |
| `audit_sample_select` | 10 ($0.01) | Selects a documented, reproducible audit or internal-control test sample from a population (a CSV export or JSON rows, up to 200,000 items).... |
| `cash_flow_forecast` | 10 ($0.01) | Builds a weekly direct-method cash forecast (13 weeks by default, up to 52) from an opening cash balance plus scheduled items: one-off or re... |
| `ecb_fx_rates` | 5 ($0.005) | Gets the European Central Bank's official euro foreign exchange reference rates (about 30 currencies, published around 16:00 CET each TARGET... |
| `ab_test_significance` | 8 ($0.008) | A/B test calculator for conversion rates. Enter visitors and conversions for control and variant and a confidence level; returns each rat... |
| `ad_metrics_calc` | 6 ($0.006) | Advertising performance calculator. From the numbers you have (spend, impressions, clicks, conversions, revenue, optionally gross margin)... |
| `box_fit_calc` | 8 ($0.008) | Shipping box picker. Enter your items (dimensions, weight, quantity) and your box sizes (inside dimensions, max weight, optional cost). C... |
| `bracket_tax_calc` | 8 ($0.008) | Progressive bracket arithmetic with rates YOU supply. Enter taxable income and a bracket table (upper limit and rate for each band); opti... |
| `cogs_costing_calc` | 10 ($0.01) | Inventory costing calculator. Enter purchase layers in date order (quantity and unit cost, including any opening stock) and the units sol... |
| `commission_calc` | 7 ($0.007) | Sales commission calculator. Enter sales, returns/chargebacks and a tier table (marginal bands, or whole-amount at the tier reached), plu... |
| `compound_interest_calc` | 6 ($0.006) | Projects the growth of a savings or investment balance with compound interest and regular contributions. Enter a starting amount, an annu... |
| `csv_column_profile` | 8 ($0.008) | Profiles a CSV before you import or clean it. Auto-detects the delimiter and header, then reports per column: non-empty and blank counts,... |
| `date_normalize_list` | 6 ($0.006) | Converts a column of messy dates into ISO YYYY-MM-DD. Understands 2026-03-04, 3/4/2026, 04.03.2026, 4 Mar 2026, March 4th 2026, 4-Mar-26,... |
| `delivery_date_estimate` | 6 ($0.006) | Estimates ship and delivery dates from an order time. Enter the order date-time, your same-day cutoff time, handling days, transit busine... |
| `early_payment_discount_calc` | 5 ($0.005) | Early payment discount calculator (for example 2/10 net 30). Enter the invoice amount, the discount percent, the days within which the di... |
| `email_list_clean` | 7 ($0.007) | Cleans a pasted list of email addresses: strips names and angle brackets ("Ann <ann@x.com>"), mailto: prefixes and stray punctuation, low... |
| `email_subject_analyze` | 6 ($0.006) | Scores email subject lines with transparent heuristics: length (and where a mobile inbox cuts it off), word count, ALL-CAPS words, exclam... |
| `employer_cost_calc` | 8 ($0.008) | Fully loaded employee or contractor cost calculator. Enter salary or hourly pay and the on-costs you pay (payroll-tax percent, bonus perc... |
| `financial_ratios_calc` | 8 ($0.008) | Computes standard business financial ratios from the statement figures you enter: current, quick and cash ratios, debt-to-equity, debt ra... |
| `fiscal_calendar_calc` | 6 ($0.006) | Fiscal calendar lookup. For any date and a fiscal-year start month (or a retail 4-4-5 / 4-5-4 / 5-4-4 calendar that starts on the Sunday... |
| `form_responses_tally` | 8 ($0.008) | Summarises form or survey submissions. Describe each question (single choice, multiple choice, rating, number or free text) and paste the... |
| `freight_class_estimate` | 8 ($0.008) | Estimates an LTL freight class from density. Enter each handling unit's dimensions (inches) and weight (lb) with quantity; the tool compu... |
| `fuzzy_match_lists` | 10 ($0.01) | Matches two lists of names (customers to invoices, supplier lists, product names, CRM exports) by similarity. Choose the algorithm (Jaro-... |
| `html_form_generate` | 8 ($0.008) | Generates clean, accessible HTML for a contact, quote-request or sign-up form from a field list: text, email, tel, url, number, date, tex... |
| `ics_calendar_generate` | 6 ($0.006) | Builds a standards-compliant iCalendar (.ics) file from a list of events. Each event takes a title, start and end (date-time or all-day d... |
| `jsonld_faq_generate` | 6 ($0.006) | Turns question and answer pairs into schema.org FAQPage JSON-LD with a ready-to-paste <script> tag. Cleans whitespace, escapes HTML-sensi... |
| `jsonld_product_generate` | 6 ($0.006) | Generates schema.org Product JSON-LD (with Offer, and AggregateRating only when you supply a real rating and count) ready to paste into a... |
| `marketplace_title_optimize` | 6 ($0.006) | Cleans and fits a product title to a marketplace's length rules (Amazon 200, eBay 80, Etsy 140, Walmart 75, Google Shopping 150, Shopify/... |
| `meeting_slot_finder` | 8 ($0.008) | Finds common free meeting slots. Give each person's busy blocks (date-time ranges in one shared local time), the days to search, the dail... |
| `money_string_parse` | 6 ($0.006) | Parses messy money text into numbers: "$1,234.50", "1.234,50 €", "€ 1 234,50", "(1,234.00)" or "1,234.50-" as negatives, "USD 1,200", "£2... |
| `name_parse_normalize` | 6 ($0.006) | Splits and tidies personal names from messy lists. Handles "Last, First", prefixes (Dr, Mr, Ms), suffixes (Jr, III, MD), middle names and... |
| `nps_survey_calc` | 6 ($0.006) | Net Promoter Score and CSAT calculator. Give a list of 0-10 scores (or counts per score) to get promoters (9-10), passives (7-8), detract... |
| `pallet_load_calc` | 8 ($0.008) | Pallet loading estimate. Enter carton dimensions and weight, the quantity to ship, and your pallet footprint, maximum stack height and we... |
| `paycheck_estimate_calc` | 10 ($0.01) | Estimates take-home pay per pay period from rates YOU enter. Give gross pay (or salary plus pay frequency, or hourly rate and hours), pre... |
| `payment_plan_split` | 6 ($0.006) | Splits an amount into an instalment plan. Enter the total, number of payments, frequency (weekly, biweekly, semi-monthly, monthly, quarte... |
| `payment_terms_parse` | 5 ($0.005) | Parses common invoice payment-terms text such as "Net 30", "2/10 net 30", "Net 15 EOM", "Due on receipt", "COD" or "1% 10 Net 45" into st... |
| `payroll_calendar_generate` | 6 ($0.006) | Generates a year of pay dates for weekly, biweekly, semi-monthly or monthly payroll. Biweekly/weekly follow your first pay date; semi-mon... |
| `proration_calc` | 5 ($0.005) | Prorates a charge by days. Give the billing period, the date a plan starts, ends or changes, and the amount; choose actual days or a 30-d... |
| `pto_accrual_calc` | 6 ($0.006) | Paid-time-off accrual calculator from policy numbers you enter: hours earned per pay period, pay frequency, accrual start date (with an o... |
| `recurring_billing_schedule` | 7 ($0.007) | Generates a dated billing schedule for a subscription, retainer or rent: choose start date, frequency (weekly, biweekly, monthly, quarter... |
| `recurring_dates_generate` | 6 ($0.006) | Generates a list of recurring dates from a simple rule: daily, weekly (chosen weekdays), monthly (a day number, the last day, or the Nth... |
| `roi_payback_calc` | 6 ($0.006) | Return on investment and payback calculator. Enter the up-front investment and the net cash flow for each period (month, quarter or year)... |
| `salary_hourly_convert` | 5 ($0.005) | Converts pay between hourly, daily, weekly, biweekly, semi-monthly, monthly and annual figures from one value you enter, using hours per... |
| `savings_goal_calc` | 5 ($0.005) | Savings goal planner. Give a target amount, what you already have and an assumed annual rate; either enter a number of months to get the... |
| `seo_meta_check` | 6 ($0.006) | Checks a page's SEO title, meta description, URL slug and H1 against common length and keyword guidelines: character count and an approxi... |
| `shipping_rate_lookup` | 8 ($0.008) | Looks up a shipping price from a rate table you supply. Enter the parcel weight (lb, oz, kg or g), the zone, and a table of weight breaks... |
| `sms_segment_calc` | 5 ($0.005) | Counts SMS segments and characters for a message. Detects whether the text fits the GSM-7 alphabet (160 characters single, 153 per part w... |
| `subscription_metrics_calc` | 8 ($0.008) | Subscription business metrics from the numbers you enter for a month: opening customers, new, churned, average revenue per account, expan... |
| `tenure_anniversary_calc` | 5 ($0.005) | Employee tenure calculator. From a hire (or start) date and an as-of date returns years, months and days of service, total days, the next... |
| `timesheet_rounding_calc` | 6 ($0.006) | Applies a time-clock rounding rule to punches and totals the hours. Enter shifts as in/out times (HH:MM, 24h; an out earlier than the in... |
| `tracking_carrier_detect` | 6 ($0.006) | Identifies the likely carrier for tracking numbers and checks the format and check digit where one exists (UPS 1Z, USPS 20-22 digit and S... |
| `utm_url_build` | 5 ($0.005) | Builds clean campaign-tagged URLs. Enter a landing URL and UTM fields (source, medium, campaign, optional term, content and id) or a list... |
| `working_hours_overlap` | 7 ($0.007) | Finds the hours when people in different time zones are all inside their working hours. Enter each person's IANA time zone (for example A... |
| `abc_inventory_analysis` | 8 ($0.008) | ABC (Pareto) classification of inventory. Enter SKUs with annual unit sales and unit cost (or annual value) and the cumulative-value cuto... |
| `allocation_split_calc` | 8 ($0.008) | Cent-exact allocation calculator. Split a total across people, departments, partners or cost centres by weights (percent, headcount, reve... |
| `bmi_calc` | 5 ($0.005) | Body-mass-index calculator for adults. Enter weight and height in metric or imperial units. Returns BMI, the standard adult category (und... |
| `catering_quantity_calc` | 6 ($0.006) | Event food-and-drink quantity planner. Enter guest count, event length, meal style (cocktail reception, lunch, dinner or buffet dinner) a... |
| `concrete_volume_calc` | 6 ($0.006) | Concrete quantity calculator for slabs, footings, walls and round columns. Enter dimensions in feet and inches (or metres), a waste allow... |
| `csv_pivot_summary` | 9 ($0.009) | Group-by and cross-tab summaries for CSV text, like a quick pivot table. Give CSV with a header row, one to three columns to group by, an... |
| `defined_terms_check` | 8 ($0.008) | Defined-terms and cross-reference checker for contracts and policy documents (a drafting QA aid, not legal review). Paste the text and it... |
| `donor_giving_summary` | 8 ($0.008) | Summarises a gift list for a nonprofit or fundraising campaign. Enter gifts (donor, date, amount, optional campaign) and an as-of date. R... |
| `event_budget_calc` | 7 ($0.007) | Event budget builder. Enter fixed items, per-guest items (catering, favors), percentage items applied to the subtotal (service charge, gr... |
| `fee_gross_up_calc` | 5 ($0.005) | Fee gross-up calculator. Tell it the net amount you want to receive after percentage and flat fees (card processing, marketplace, platfor... |
| `fixed_width_table_parse` | 6 ($0.006) | Turn space-aligned, fixed-width text (command output, legacy reports, bank or mainframe exports, pasted tables without delimiters) into r... |
| `fleet_cost_per_mile_calc` | 8 ($0.008) | Fleet cost-per-mile calculator. For each vehicle enter miles driven and its costs for the period: fuel, maintenance and tires, insurance,... |
| `flip_profit_calc` | 8 ($0.008) | House-flip profit calculator. Enter after-repair value, purchase price, rehab budget, holding months with monthly carrying costs, buying... |
| `flooring_estimate_calc` | 6 ($0.006) | Flooring quantity estimator. Enter rooms (or a total area), a waste percentage (default 10%, higher for diagonal or patterned layouts), t... |
| `fuel_cost_trip_calc` | 5 ($0.005) | Trip fuel cost calculator. Enter distance (miles or km), fuel efficiency (mpg or litres per 100 km), fuel price per gallon or litre, opti... |
| `gift_range_chart_calc` | 6 ($0.006) | Builds a campaign gift-range (gift pyramid) chart from a fundraising goal. Enter the goal, the top gift as a percentage of goal and your... |
| `gmroi_calc` | 6 ($0.006) | Gross margin return on inventory investment (GMROI) calculator. Enter net sales, cost of goods sold and either average inventory at cost... |
| `gpa_calc` | 6 ($0.006) | GPA calculator. Enter courses with credits and letter grades (A+ to F, plus pass/fail and withdrawal which are excluded), choose the grad... |
| `grade_curve_stats` | 7 ($0.007) | Class score statistics and curving. Paste a list of scores and the maximum points. Returns mean, median, mode, standard deviation, quarti... |
| `grant_budget_builder` | 7 ($0.007) | Builds a grant budget total. Enter direct cost lines by category (flag lines excluded from the indirect base such as equipment or subawar... |
| `heart_rate_zones_calc` | 5 ($0.005) | Heart-rate training zone calculator. Enter age (or a measured maximum heart rate) and optionally resting heart rate. Returns five zones a... |
| `lease_payment_calc` | 6 ($0.006) | Vehicle or equipment lease payment calculator. Enter the capitalised cost, cap-cost reduction (down payment), residual value (amount or p... |
| `list_set_compare` | 6 ($0.006) | Compare two lists the way a spreadsheet user would: what is only in A, only in B, and in both, plus union size and Jaccard overlap. Items... |
| `lumber_board_feet_calc` | 6 ($0.006) | Lumber calculator. Part one converts pieces (thickness and width in inches, length in feet, quantity) to board feet with cost at a price... |
| `markdown_table_convert` | 7 ($0.007) | Convert a table between CSV, TSV, Markdown (pipe) tables and HTML tables. Paste any of the four and pick the output; the input format is... |
| `menu_price_calc` | 6 ($0.006) | Menu pricing and menu engineering. For each dish enter its food cost and, optionally, current price and units sold. Returns the price nee... |
| `mileage_log_summary` | 6 ($0.006) | Summarises a mileage log. Enter trips with a date, miles (or km) and a purpose, and the per-mile rates you want to apply for each purpose... |
| `mortgage_piti_calc` | 6 ($0.006) | Home-loan monthly cost calculator. Enter price, down payment (amount or percent), rate, term, and optional property tax, insurance, HOA a... |
| `pace_calc` | 5 ($0.005) | Running and cycling pace calculator. Enter any two of distance, time and pace to get the third, in miles or kilometres. Returns pace per... |
| `paint_coverage_calc` | 6 ($0.006) | Paint estimator. Enter each room's length, width and height, number and size of doors and windows to subtract, whether to paint the ceili... |
| `pii_pattern_redact` | 9 ($0.009) | Redact personal-data patterns from text before sharing or pasting it elsewhere. Finds email addresses, US-style and international phone n... |
| `prepaid_amortization_schedule` | 7 ($0.007) | Prepaid-expense (or deferred-revenue) amortization schedule. Enter the amount, service start date and number of months. Choose equal mont... |
| `prime_cost_calc` | 6 ($0.006) | Restaurant prime-cost and break-even calculator. Enter sales for a period, food and beverage cost of goods, labour (wages plus payroll co... |
| `queue_staffing_calc` | 7 ($0.007) | Contact-centre staffing calculator using the Erlang C model. Enter contacts per interval, average handle time, interval length, a service... |
| `recipe_cost_calc` | 8 ($0.008) | Recipe costing for kitchens and food businesses. For each ingredient enter the amount used and what you pay (purchase quantity, unit and... |
| `recipe_scale_convert` | 6 ($0.006) | Scales a recipe to a new number of servings and converts units. Enter ingredients with amounts and units (including fractions like "1 1/2... |
| `rental_yield_calc` | 7 ($0.007) | Rental property return calculator. Enter purchase price, closing and rehab costs, monthly rent, vacancy, operating expenses (tax, insuran... |
| `reorder_point_calc` | 8 ($0.008) | Inventory reorder calculator. From average daily demand (or a demand history list), lead time, optional lead-time and demand variability... |
| `roofing_materials_calc` | 6 ($0.006) | Roofing materials estimator. Enter the building footprint, overhang, roof pitch (rise per 12 inches of run) and complexity (simple gable... |
| `seating_table_layout_calc` | 5 ($0.005) | Seating planner. Enter the guest count, seats per table and any groups (families, teams) that should sit together, plus optional seats re... |
| `sell_through_calc` | 6 ($0.006) | Sell-through analysis for retail and wholesale. Enter beginning inventory, units received and units sold, either for the whole assortment... |
| `shrink_calc` | 6 ($0.006) | Inventory shrinkage calculator. Enter the book (system) inventory, the physical count, unit cost and sales for the period, plus any cause... |
| `sla_deadline_calc` | 8 ($0.008) | Support-ticket SLA deadline calculator. Enter tickets with creation times (local time) and SLA targets by priority, choose calendar-hours... |
| `square_footage_calc` | 5 ($0.005) | Area calculator for floor plans and quotes. List areas as rectangles, circles, triangles or multi-rectangle (L-shaped) rooms, with an opt... |
| `support_metrics_calc` | 6 ($0.006) | Customer-support performance metrics from a ticket list. Enter tickets with created, first-response and resolved times, optional CSAT sco... |
| `term_dates_calc` | 6 ($0.006) | Contract term and notice-date calculator (arithmetic, not legal advice). Enter a start date, the term in years, months and/or days, an op... |
| `ticket_pricing_scenarios` | 7 ($0.007) | Event ticket revenue and break-even planner. Enter capacity, ticket tiers (price and share of capacity), fees (percentage and per-ticket,... |
| `weighted_grade_calc` | 6 ($0.006) | Weighted course-grade calculator. Enter grade categories with weights (homework 20%, exams 50% and so on) and their scores as earned/poss... |
| `ab_test_calc` | 10 ($0.01) | Statistics for experiments, done right. proportions: give 2 to 4 variants with visitors and conversions (first is the control) and get ea... |
| `astro_calc` | 10 ($0.01) | Astronomy for planning shoots, solar installs, events, fishing, gardening or app features. For a latitude, longitude and calendar date, r... |
| `checksum_calc` | 5 ($0.005) | Computes the non-cryptographic checksums and hashes used in protocols, file formats and hash tables, from text (UTF-8), hex bytes or base... |
| `conventional_commits` | 10 ($0.01) | Feed in commit messages (an array, or raw git log text split on a separator line) and get each one parsed against the Conventional Commit... |
| `cron_build` | 5 ($0.005) | Turn a schedule phrase such as 'every weekday at 9:30', 'every 15 minutes', 'monthly on the 1st at 03:00', 'every monday and friday at 5p... |
| `css_tools` | 10 ($0.01) | Four operations on CSS text up to 9,000 characters. minify: remove comments (keeping /*! license */ comments), collapse whitespace, short... |
| `csv_join` | 10 ($0.01) | Joins two CSV files on one or more key columns using a hash join, like SQL or a spreadsheet VLOOKUP that does not stop at the first match... |
| `csv_stats` | 10 ($0.01) | Profiles a CSV so you can see what is in it before you use it. Handles quotes, embedded newlines, BOM, CRLF and a chosen or auto-detected... |
| `data_aggregate` | 10 ($0.01) | A small analytics engine for JSON rows (array of objects, up to 170 rows and 40 fields). Filter with simple conditions (eq, ne, gt, gte,... |
| `dns_policy_parse` | 5 ($0.005) | Paste the TXT record text you already fetched and get a structured analysis. SPF: every mechanism and qualifier, includes and redirects,... |
| `dockerfile_lint` | 10 ($0.01) | Static review of a Dockerfile in the style of hadolint, without running anything. Parses instructions with line continuations, heredocs a... |
| `email_header_parse` | 10 ($0.01) | Paste the raw headers of an email (Show original / View source) and get a readable analysis. Unfolds headers and decodes RFC 2047 encoded... |
| `expression_eval` | 10 ($0.01) | Evaluate math without eval(). Supports + - * / % ^ (and **), unary minus, parentheses, implicit multiplication (2pi, 3(4+5), 2x), factori... |
| `fraction_calc` | 5 ($0.005) | Exact rational arithmetic with BigInt. Operations: eval (an expression with + - * / ^ and parentheses over fractions, mixed numbers like... |
| `hex_dump` | 5 ($0.005) | Inspect or rebuild binary data without leaving the browser. dump: give text (UTF-8), a hex string or base64 and get a classic hex dump (o... |
| `html_extract` | 10 ($0.01) | Turns an HTML document you already have into structured data, without a browser or network. Pick what you need: meta (title, description,... |
| `http_request_convert` | 10 ($0.01) | Paste a curl command (including the multi-line, browser DevTools 'Copy as cURL' style with -H, -d, --data-raw, --data-urlencode, -F, -u,... |
| `i18n_convert` | 10 ($0.01) | Converts localization files between formats and audits translations. convert: JSON (nested or flat), Java .properties, gettext PO (msgid... |
| `ics_convert` | 10 ($0.01) | Work with calendar files without a calendar app. parse: read .ics text (unfolds long lines, unescapes text, understands DTSTART/DTEND wit... |
| `id_inspect` | 5 ($0.005) | Paste an identifier and learn what it is and what it reveals. Detects and decodes UUIDs (version 1 through 8, variant, nil and max; embed... |
| `ini_json_convert` | 5 ($0.005) | Converts INI files, Java .properties files and dotenv-style files to JSON and JSON back to INI or .properties. Handles [sections] and dot... |
| `json_merge` | 5 ($0.005) | Combines JSON documents the way config systems do. deep: merge 2 to 10 objects left to right (later wins) with an array strategy (replace... |
| `json_repair` | 10 ($0.01) | Turns almost-JSON into valid JSON and tells you exactly what it fixed. Handles single or smart quotes, unquoted keys and barewords, trail... |
| `markdown_toc` | 5 ($0.005) | Builds a table of contents from Markdown headings (ATX # style and Setext underlines), ignoring headings inside fenced code blocks, HTML... |
| `matrix_calc` | 5 ($0.005) | Linear algebra for small and medium matrices. Operations: determinant, inverse, rank, rref (reduced row echelon form), solve (A x = b, re... |
| `meeting_planner` | 10 ($0.01) | Find the best time for a meeting across people in different IANA time zones. Give each participant's zone and working hours (default 09:0... |
| `number_theory` | 5 ($0.005) | Exact integer math using BigInt, for puzzles, cryptography teaching, hashing parameters and interview prep. Operations: is_prime (determi... |
| `openapi_summarize` | 10 ($0.01) | Paste an OpenAPI 3.x or Swagger 2.0 document as JSON (convert YAML first with yaml_json_convert) and get a compact digest: title, version... |
| `patch_apply` | 5 ($0.005) | Takes original text and a unified diff (the output of diff -u or git diff for one file) and returns the patched text. Each hunk is locate... |
| `pem_inspect` | 10 ($0.01) | Paste one or more PEM blocks (a certificate, a full chain bundle, a CSR, or a public key) and get a decoded summary using a built-in ASN.... |
| `robots_txt_check` | 5 ($0.005) | Parses a robots.txt file and answers the question crawlers answer: is this URL allowed for this user agent? Implements the Google/RFC 930... |
| `rrule_expand` | 10 ($0.01) | Expand an iCalendar RFC 5545 recurrence rule into concrete occurrences. Supports FREQ (YEARLY, MONTHLY, WEEKLY, DAILY, HOURLY, MINUTELY),... |
| `seo_meta_tags` | 5 ($0.005) | Give a page's title, description, URL and image and get a ready-to-paste <head> block: title, meta description, canonical, robots, viewpo... |
| `sitemap_tools` | 5 ($0.005) | Two jobs. parse: read a sitemap.xml (urlset) or sitemap index and return every URL with lastmod, changefreq, priority, images and alterna... |
| `sql_ddl_parse` | 10 ($0.01) | Paste CREATE TABLE / CREATE INDEX / ALTER TABLE ... ADD CONSTRAINT statements (a pg_dump --schema-only or mysqldump --no-data file works)... |
| `ssh_key_fingerprint` | 5 ($0.005) | Paste one or many OpenSSH public key lines (the contents of id_ed25519.pub, authorized_keys or a GitHub .keys file) and get, for each: ke... |
| `stack_trace_parse` | 5 ($0.005) | Parses a pasted stack trace or crash log into structured data. Auto-detects the language (V8/Node/Chrome, Firefox/Safari, Python, Java/Ko... |
| `stats_describe` | 5 ($0.005) | Give a list of up to 1,000 numbers and get a complete descriptive summary: count, sum, min, max, range, mean, median, mode(s), geometric... |
| `string_similarity` | 5 ($0.005) | Measures how alike two strings are with six standard metrics: Levenshtein edit distance, Damerau-Levenshtein (adjacent swaps count as one... |
| `subtitle_convert` | 5 ($0.005) | Converts subtitle files between SubRip (SRT), WebVTT and YouTube SBV, and extracts a plain-text transcript. Parses cues (index, start, en... |
| `table_format` | 5 ($0.005) | Turns rows of data (arrays or objects, up to 200 rows and 50 columns (at most 1,500 cells)) into a clean text table: GitHub Markdown (wit... |
| `text_chunk` | 5 ($0.005) | Splits long text into chunks ready for embedding, retrieval or prompt windows. Size is measured in characters, words or estimated tokens... |
| `text_cipher` | 5 ($0.005) | Encodes and decodes with classic ciphers for puzzles, CTFs, teaching and obfuscation: Caesar (any shift), ROT13, ROT47, Atbash, Vigenere... |
| `text_extract` | 5 ($0.005) | Pulls structured entities out of up to 15,000 characters of free text: email addresses, URLs (with scheme, host, path, query), domains, I... |
| `text_merge3` | 10 ($0.01) | Merges two versions of a text that both started from the same base, the way git merge does for a single file. Line-based Myers diff of ba... |
| `text_normalize` | 5 ($0.005) | Runs an ordered pipeline of cleanup steps over up to 20,000 characters and reports what each step changed. Steps: nfc, nfkc, strip_accent... |
| `text_redact` | 10 ($0.01) | Finds and masks personal data and secrets in up to 25,000 characters of text before it goes to a log, a ticket, a prompt or a vendor. Det... |
| `trend_forecast` | 5 ($0.005) | Forecast the next few values of a numeric series (sales per month, daily signups, weekly traffic) with classic, explainable methods: naiv... |
| `unicode_inspect` | 5 ($0.005) | Shows exactly what is inside a string: every code point (up to 300 listed) with U+ hex, general category, script, UTF-8 bytes and UTF-16... |
| `utm_tools` | 5 ($0.005) | Three modes for campaign links. build: add UTM parameters (source, medium, campaign, term, content, id) to a URL, normalized to lowercase... |
| `ascii_chart` | 5 ($0.005) | Draws a text chart from a list of numbers for terminals, READMEs, commit messages, chat and plain-text email. Types: bar (horizontal, wit... |
| `availability_calc` | 5 ($0.005) | Uptime math for SLAs, SLOs and architecture reviews. Turn an availability percentage (99.9, 99.99...) into allowed downtime per day, week... |
| `backoff_calc` | 5 ($0.005) | Plans retry delays for APIs, queues and clients. Choose a strategy (fixed, linear, exponential), base delay, factor, cap, number of retri... |
| `base_codecs` | 5 ($0.005) | Encode and decode the less common binary-to-text formats. base58 (Bitcoin alphabet, leading zeros preserved), base58check (adds or verifi... |
| `bond_calc` | 10 ($0.01) | Standard fixed-income arithmetic for a plain bullet bond (face value, annual coupon rate, 1, 2, 4 or 12 payments per year, whole number o... |
| `calendar_convert` | 5 ($0.005) | Converts one date between calendar systems. Give a date (year-month-day) in the Gregorian calendar, or in another calendar by naming from... |
| `cbor_msgpack_codec` | 5 ($0.005) | Encodes JSON into CBOR (RFC 8949) or MessagePack and returns hex, base64 and a size comparison against JSON and the other format, or deco... |
| `chmod_calc` | 5 ($0.005) | Explains and converts Unix file permissions. Give a mode as octal (755, 0644, 4755, 1777) or as an ls -l string (rwxr-xr-x, -rwsr-xr-x, d... |
| `cidr_aggregate` | 5 ($0.005) | Cleans up and combines lists of network ranges for firewall rules, allow-lists, routing tables and cloud security groups. Pass up to 250... |
| `complexity_fit` | 5 ($0.005) | Estimates the growth class of an algorithm from measurements. Give pairs of input size n and measured time (any unit) as points [{n, time... |
| `coord_convert` | 5 ($0.005) | Converts a geographic coordinate between formats. Give either lat and lon numbers, or a coordinate string in almost any common form: deci... |
| `cors_check` | 5 ($0.005) | Models the browser's CORS decision for one cross-origin request. Give the page origin, method, any custom request headers, content type a... |
| `critical_path_calc` | 5 ($0.005) | Project scheduling math for up to 300 tasks. Give each task an id, a duration (or optimistic/likely/pessimistic PERT estimates) and the i... |
| `csp_evaluate` | 5 ($0.005) | Paste a Content-Security-Policy header value to get a prioritised audit with a rough A-F grade. Flags: no script restriction, 'unsafe-inl... |
| `date_format_convert` | 5 ($0.005) | Translates a date/time format string between strftime (C, Python, Ruby, shell), Moment.js / Day.js, Unicode LDML (Java DateTimeFormatter,... |
| `diagnostic_test_calc` | 10 ($0.01) | Educational calculator for the arithmetic of screening and diagnostic tests. Give sensitivity, specificity and prevalence (as fractions),... |
| `geometry_calc` | 5 ($0.005) | Computational geometry in one call. shape: area, perimeter, volume or surface area for circle, ellipse, rectangle, regular polygon, spher... |
| `graph_tools` | 5 ($0.005) | Analyses a small graph given as an edge list (up to 200 nodes and 700 edges). Edges can be [from, to, weight?] arrays or strings like 'A-... |
| `grid_pathfind` | 5 ($0.005) | Finds the shortest route across a grid map drawn as text. Characters: . open cell, # (or X) wall, digits 1-9 terrain cost (entering the c... |
| `hypothesis_tests` | 10 ($0.01) | Runs classical significance tests on your numbers and returns the statistic, degrees of freedom, p-value, effect size, confidence interva... |
| `ipv6_calc` | 5 ($0.005) | Parses an IPv6 address (any valid notation, including embedded IPv4 like ::ffff:192.0.2.1, brackets and zone IDs) and returns the full ex... |
| `jsonl_tools` | 5 ($0.005) | Works on JSON Lines / NDJSON text you already have (log exports, BigQuery and OpenAI batch files, data dumps). mode validate (default) ch... |
| `license_detect` | 10 ($0.01) | Paste a LICENSE file, a source-file header or an SPDX-License-Identifier line and get the detected SPDX license (MIT, MIT-0, ISC, 0BSD, B... |
| `locale_format` | 5 ($0.005) | Shows how the same value is written in different locales (CLDR data from the runtime's Intl). Pass 1-8 locale tags (en-US, de-DE, fr-FR,... |
| `log_pattern_miner` | 10 ($0.01) | Turns thousands of repetitive log lines into a short list of message templates, the way Drain and similar log parsers do. Each line is ma... |
| `mac_tools` | 5 ($0.005) | Works with MAC addresses. Pass up to 100 addresses in any common notation (aa:bb:cc:dd:ee:ff, aa-bb-cc-dd-ee-ff, Cisco aabb.ccdd.eeff, ba... |
| `markdown_lint` | 5 ($0.005) | Lints Markdown text the way markdownlint does and returns issues with line numbers, rule codes, severity and a message. Checks: heading l... |
| `media_calc` | 5 ($0.005) | Planning arithmetic for video and audio. file_size: size from video/audio bitrate and duration (with container overhead), or the video bi... |
| `mime_parse` | 5 ($0.005) | Parses a raw email (RFC 5322 headers, MIME body) and returns its structure. You get the key headers (From, To, Cc, Subject with RFC 2047... |
| `monte_carlo_sim` | 10 ($0.01) | Runs a seeded Monte Carlo simulation. Define up to 12 named random variables (normal, uniform, triangular, lognormal, exponential, bernou... |
| `option_pricing` | 10 ($0.01) | Textbook option arithmetic for an equity-style option with a continuous dividend yield. Give spot, strike, time to expiry (years or days)... |
| `package_json_lint` | 5 ($0.005) | Reviews a package.json (paste the text or send the object) without touching a registry. Checks the name (npm naming rules, reserved names... |
| `poker_odds` | 10 ($0.01) | Calculates Texas Hold'em hand equity. Give 1-9 hole-card hands (like ['As','Ks']), an optional board of 3, 4 or 5 cards, optional dead ca... |
| `probabilistic_sizing` | 5 ($0.005) | Sizes the common probabilistic data structures and answers hash-collision questions. kind=bloom: from item count and target false-positiv... |
| `protobuf_decode_raw` | 5 ($0.005) | Decodes protobuf (or gRPC-framed) bytes given as hex or base64 without needing the .proto file, like protoc --decode_raw but with more hi... |
| `redirect_rules_convert` | 5 ($0.005) | Converts redirect and rewrite rules between Netlify _redirects, Cloudflare Pages _redirects, Vercel redirects/rewrites JSON, nginx (rewri... |
| `refinance_breakeven` | 5 ($0.005) | Compares keeping a fixed-rate loan with refinancing it. Enter the current balance, rate and remaining months (or the current payment), th... |
| `regex_explain` | 5 ($0.005) | Paste a regular expression (without the surrounding slashes) and optional flags and get a plain-English reading, a token-by-token breakdo... |
| `retirement_projection` | 10 ($0.01) | A simple two-phase projection under constant assumptions you choose. Saving phase: current savings plus an annual contribution (optionall... |
| `shift_roster` | 5 ($0.005) | Builds a day-by-day shift roster for up to 16 people, 6 shift types and 28 days. Set how many staff each shift needs (and its hours), a m... |
| `storage_calc` | 5 ($0.005) | Capacity-planning math for storage. RAID: for levels 0, 1, 5, 6, 10, 50 and 60 returns raw and usable capacity (TB and TiB), efficiency,... |
| `struct_pack` | 5 ($0.005) | Packs values into a binary record, unpacks hex into values, or just describes the layout, using Python struct format strings. Byte order... |
| `sudoku_solve` | 5 ($0.005) | Validates and solves a standard 9x9 Sudoku. Give the puzzle as an 81-character string (digits 1-9, with 0 or . for blanks; spaces, dashes... |
| `svg_chart` | 5 ($0.005) | Builds a clean, standalone SVG chart from data, ready to save as a .svg file, embed in HTML or paste into docs. Types: bar (grouped, mult... |
| `text_layout` | 5 ($0.005) | Lays out plain text for terminals, READMEs, emails and CLI output. Modes: wrap (greedy word wrap with paragraph preservation, indent, han... |
| `totp_calc` | 5 ($0.005) | Computes one-time passwords with WebCrypto HMAC. generate (default): a TOTP code for a time (ISO or Unix seconds; default now) with perio... |
| `tournament_bracket` | 5 ($0.005) | Generates tournament structures for 2 to 64 teams or players. Single elimination uses standard seeding (1 vs lowest, top seeds kept apart... |
| `tsconfig_explain` | 5 ($0.005) | Paste a tsconfig.json (comments and trailing commas are fine) and get each compilerOption explained in one line and grouped (language, mo... |
| `unified_diff_stat` | 5 ($0.005) | Reads a unified diff (git diff, git show, diff -u or a pull-request .diff) and summarizes it. Returns files changed, insertions, deletion... |
| `yaml_lint` | 5 ($0.005) | Lints YAML text you already have (Kubernetes, GitHub Actions, docker-compose, OpenAPI, Ansible, CI configs) for the mistakes that cause s... |
| `a2a_agent_card_validate` | 10 ($0.01) | Checks an A2A Agent Card (the JSON served at /.well-known/agent-card.json) against the A2A protocol: required fields (protocolVersion, na... |
| `agent_budget_guard` | 5 ($0.005) | A spend guard for autonomous agents: give a budget (USD or credits), what is already spent, and the planned calls or purchases (each with... |
| `agent_spend_report` | 5 ($0.005) | Turns a list of paid calls (entries with timestamp, tool, credits or USD, and success) or CSV into a spend report: totals in credits and ... |
| `benford_check` | 5 ($0.005) | Tests whether the leading digits of a set of amounts (invoices, expenses, payments, transaction values) follow Benford's law, a standard ... |
| `caip_id_parse` | 5 ($0.005) | Parses chain-agnostic identifiers used by x402, wallets and agent payment protocols: CAIP-2 chain ids (eip155:8453, solana:5eykt4UsFv8P8N... |
| `data_rules_validate` | 10 ($0.01) | Checks records (JSON objects or CSV) against rules you declare, without code: required fields, types and formats (number, integer, boolea... |
| `eip3009_typed_data_build` | 10 ($0.01) | Builds the exact EIP-3009 TransferWithAuthorization typed data (types, domain, message) for an x402 'exact' payment on an EVM network, re... |
| `evm_address_checksum` | 5 ($0.005) | Checks up to 50 Ethereum-style (EVM) addresses: format, EIP-55 mixed-case checksum (catches typos before a payment), the checksummed form... |
| `json_schema_codegen` | 10 ($0.01) | Writes source code for the types a JSON Schema describes, so an agent or developer can use a tool's input or output safely: TypeScript in... |
| `json_schema_convert` | 10 ($0.01) | Rewrites a schema for another dialect and lists every change: definitions <-> $defs (with $ref paths rewritten), tuple items arrays <-> p... |
| `json_schema_diff` | 10 ($0.01) | Compares an old and a new JSON Schema and classifies every change as breaking or not for the side you care about: 'input' (callers send d... |
| `json_schema_sample` | 5 ($0.005) | Creates example instances that validate against a JSON Schema, for testing tool calls, mocking API responses or showing agents a correct ... |
| `jsonrpc_message_validate` | 5 ($0.005) | Checks JSON-RPC 2.0 messages as used by MCP and A2A: jsonrpc "2.0", id rules (string or integer; not null in MCP; none on notifications),... |
| `llm_tool_schema_convert` | 10 ($0.01) | Converts one or many function/tool definitions between MCP (name, description, inputSchema), OpenAI Chat Completions (type function with ... |
| `llms_txt_validate` | 5 ($0.005) | Checks an llms.txt file against the llmstxt.org proposal: exactly one H1 title as the first content, an optional blockquote summary, free... |
| `mcp_config_generate` | 5 ($0.005) | Writes copy-paste MCP configuration for a remote (streamable HTTP) or local (stdio) MCP server for the common clients: Claude Desktop (vi... |
| `mcp_server_json_validate` | 10 ($0.01) | Checks a server.json for the official MCP Registry: reverse-DNS name with one slash (io.github.user/server or com.example/server), descri... |
| `mcp_to_openapi` | 10 ($0.01) | Builds an OpenAPI 3.1 document from MCP tools (or a tools/list response) so MCP servers can be listed in REST catalogs, API gateways and ... |
| `mcp_tool_schema_lint` | 10 ($0.01) | Checks MCP tool definitions, or a whole tools/list response, the way MCP clients and model providers will see them: tool name rules (and ... |
| `openapi_lint` | 10 ($0.01) | Checks an OpenAPI 3.0 / 3.1 document (JSON) for the problems that break code generators, API gateways and OpenAPI-to-agent-tool converter... |
| `openapi_to_mcp_tools` | 15 ($0.015) | Turns every operation of an OpenAPI 3.0 or 3.1 document (JSON) into an MCP tool definition: a valid, unique tool name from the operationI... |
| `referential_integrity_check` | 5 ($0.005) | Checks that rows in a child table point at rows that exist in a parent table (orders -> customers, line items -> invoices, events -> devi... |
| `schema_drift_detect` | 10 ($0.01) | Compares a baseline batch with a new batch of the same data (JSON records or CSV) and reports what changed before it breaks a pipeline or... |
| `timeseries_gap_check` | 5 ($0.005) | Checks a series of timestamps (ISO dates or unix seconds / milliseconds, or one column of records or CSV) for the problems that break das... |
| `token_amount_convert` | 5 ($0.005) | Exact (BigInt, no floating point) conversion of a payment amount between human decimal token amounts, atomic integer units (USDC has 6 de... |
| `tool_args_check` | 5 ($0.005) | Validates arguments against the exact input schema of one of this API's tools and repairs common agent mistakes before a paid call: lists... |
| `tool_price_compare` | 5 ($0.005) | Searches this API's own tool catalog by task keywords and lists matching tools with their price per successful call (credits and USD), ra... |
| `webhook_signature_verify` | 10 ($0.01) | Checks that a webhook really came from the sender before an agent acts on it (payment succeeded, order paid, repo pushed). Recomputes the... |
| `world_workflow_run` | 5 ($0.005) + each successful step's credits | Runs up to 5 of this API's own pure tools as one workflow, so an agent makes one call instead of five: either give an objective with step... |
| `x402_payment_inspect` | 10 ($0.01) | Decodes an x402 payment payload (base64 PAYMENT-SIGNATURE for v2 or X-PAYMENT for v1, exact scheme on EVM) and checks it against the sell... |
| `x402_receipt_check` | 5 ($0.005) | Decodes the PAYMENT-RESPONSE (v2) or X-PAYMENT-RESPONSE (v1) header a seller returns after an x402 payment settles, and checks it: succes... |
| `x402_requirements_build` | 10 ($0.01) | For sellers: turns a price and a payout address into a correct x402 402 response. Converts a USD price to exact USDC atomic units (6 deci... |
| `x402_requirements_parse` | 10 ($0.01) | Decodes an x402 payment challenge (the JSON body of an HTTP 402 response, or the base64 PAYMENT-REQUIRED header; x402 v1 and v2) and norm... |
| `approval_route_calc` | 6 ($0.006) | Spend-approval router. Define your approval rules (an optional category, an upper amount limit or none, and the approver roles) and a req... |
| `bradford_factor_calc` | 5 ($0.005) | Bradford Factor calculator for absence patterns: the score is spells squared times total days (S x S x D). Enter absence periods (start a... |
| `bundle_pricing_calc` | 6 ($0.006) | Bundle pricing calculator. List the items in a bundle (price, optional unit cost, quantity) and either a bundle discount percentage or a ... |
| `checklist_status_report` | 6 ($0.006) | Status report for a generic labeled checklist (project launch, onboarding, audit preparation, vendor setup, event prep). Enter items with... |
| `compa_ratio_calc` | 6 ($0.006) | Compa-ratio and range-penetration calculator. For each person enter the salary and the pay-range minimum, maximum and optional midpoint (... |
| `coverage_gap_calc` | 8 ($0.008) | Staffing coverage gap finder for one day pattern. Enter the number of people you need in each of the 24 hours and your shifts (start, end... |
| `credit_note_calc` | 7 ($0.007) | Credit-note calculator. Enter the original invoice lines (quantity, unit price, tax rate you supply) and choose how to credit: the full i... |
| `csv_formula_safe_export` | 7 ($0.007) | Safe CSV writer for spreadsheets. Give rows (objects or arrays), optional column order and delimiter, and get a CSV string where every ce... |
| `discount_stack_calc` | 7 ($0.007) | Cart discount stacking calculator. Enter cart lines (SKU, quantity, unit price) and an ordered list of discounts: percent off, fixed amou... |
| `document_review_schedule` | 5 ($0.005) | Document and policy review scheduler. Enter documents (name, owner, last-reviewed date, review cycle in months) and an as-of date. Return... |
| `dunning_schedule_calc` | 6 ($0.006) | Payment-reminder (dunning) calendar. Give an invoice due date and the reminder stages you want (name and days before or after the due dat... |
| `email_signature_generate` | 7 ($0.007) | Email signature builder. Give a name, title, company, phone, email, website, optional address, up to five social links and an optional lo... |
| `form_submission_validate` | 9 ($0.009) | Validate one form submission against a field list. Define up to 40 fields (name, type, label, required, min and max, length limits, allow... |
| `fte_conversion_calc` | 5 ($0.005) | Full-time-equivalent (FTE) converter. Enter each person's weekly hours (or a plain list of hours) and the weekly hours that count as full... |
| `headcount_plan_calc` | 8 ($0.008) | Headcount planning model. Enter current headcount, a target to reach in N months (up to 36), expected annual attrition and an optional ti... |
| `invoice_fields_checklist` | 6 ($0.006) | Generic invoice completeness checklist. Paste the fields of an invoice (number, dates, seller and buyer, tax IDs, currency, lines, subtot... |
| `marketplace_profit_calc` | 7 ($0.007) | Per-unit profit calculator for marketplace and online sellers. Enter price, item cost, shipping charged and shipping paid, packaging, ref... |
| `meeting_minutes_format` | 6 ($0.006) | Meeting minutes formatter. Give a title, date, attendees, agenda items, decisions, action items (owner, task, due date) and free-text not... |
| `merit_budget_calc` | 8 ($0.008) | Merit-increase budget calculator. Enter employees (an ID, current salary and a rating label), your rating-to-percentage matrix and, optio... |
| `oee_calc` | 6 ($0.006) | Overall Equipment Effectiveness (OEE) calculator for one or more machines or lines. Enter planned production time, downtime, ideal cycle ... |
| `product_feed_validate` | 8 ($0.008) | Product-feed row validator for shopping and marketplace feeds. Enter up to 30 products (id, title, description, link, image link, price, ... |
| `product_variant_matrix` | 6 ($0.006) | E-commerce variant generator. Give a product code, up to three options (for example Size and Color, up to 10 values each), a base price, ... |
| `rating_summary_calc` | 6 ($0.006) | Review and rating summary. Enter the count of ratings at each level (for example 1 to 5 stars) for one product, or for up to 30 products.... |
| `record_disposal_dates_calc` | 6 ($0.006) | Records disposal-date calculator for an internal retention schedule. You supply the retention periods (per category, in months or years, ... |
| `retainage_calc` | 8 ($0.008) | Progress-billing and retainage calculator for a schedule of values (the kind used on construction and long-running service contracts). Fo... |
| `return_analysis_calc` | 6 ($0.006) | Return-rate analysis for online stores. Enter units sold and returned per SKU (with price and unit cost if you want money figures), optio... |
| `scorecard_rank_calc` | 7 ($0.007) | Structured interview scorecard aggregator. Define criteria with weights and scale maximums, then enter each candidate's scores per criter... |
| `three_way_match_calc` | 9 ($0.009) | Accounts-payable three-way match. Enter purchase-order lines, goods-received lines and invoice lines (keyed by SKU or item code) with opt... |
| `training_expiry_report` | 6 ($0.006) | Training currency tracker. Enter people, courses (with a validity period in months, or none) and completion records, plus an as-of date a... |
| `turnover_rate_calc` | 6 ($0.006) | Employee turnover and retention rates. Enter start and end headcount, separations (total or split voluntary and involuntary), the period ... |
| `utilization_rate_calc` | 5 ($0.005) | Utilization calculator for consultants, agencies and service teams. Enter billable hours, optional non-billable hours, available hours an... |
| `vcard_generate` | 6 ($0.006) | vCard (.vcf) generator. Give up to 10 contacts with name, organization, title, phones, emails, URLs, address and note, and choose version... |
| `vendor_risk_score_calc` | 7 ($0.007) | Generic vendor questionnaire scorer. Enter questions (category, weight, optional critical flag) with answers yes, partial, no or na, and ... |
| `battery_life_calc` | 5 ($0.005) | Sizing a battery for a sensor, tracker or beacon comes down to averaging a repeating current profile. Give the cell capacity in mAh and t... |
| `cart_validate` | 5 ($0.005) | Validates a shopping cart or order draft before an agent pays or submits it. Each item needs a sku (or id) and a whole-number quantity, p... |
| `cloudevents_validate` | 5 ($0.005) | Validates an event against the CloudEvents 1.0 specification, the envelope used by Knative, Azure Event Grid, Google Eventarc, AWS EventB... |
| `counter_rate_calc` | 5 ($0.005) | Cumulative counters (network interface octets, request totals, energy meter pulses, SNMP and Prometheus-style counters) only mean somethi... |
| `device_id_validate` | 5 ($0.005) | Validates the identifiers an IoT or fleet agent handles when registering devices and SIM cards, and decodes their parts. IMEI (15 digits,... |
| `event_stream_reconcile` | 10 ($0.01) | Webhooks and queues deliver at least once and in any order. Given up to 500 received events this tool tells an agent what actually happen... |
| `idempotency_key` | 5 ($0.005) | Helps agents retry POST requests safely. mode build (default) derives an Idempotency-Key from a request ({ method, path or url, body, sco... |
| `invoice_reconcile` | 5 ($0.005) | Checks a vendor invoice or order confirmation that an agent is about to approve. Give the lines (quantity, unit_price, optional tax_rate_... |
| `json_canonicalize` | 5 ($0.005) | Rewrites JSON into its canonical form so that the same data always gives the same bytes: object keys sorted by UTF-16 code unit, no white... |
| `json_log_scrub` | 5 ($0.005) | A safety net an agent can run before it writes a log line, files a ticket, pastes an API response into a prompt or sends diagnostics to a... |
| `json_schema_lint` | 5 ($0.005) | Static analysis of a JSON Schema document, as opposed to validating data against one. Finds the mistakes that silently make a schema usel... |
| `llm_schema_compat` | 10 ($0.01) | Agent builders discover too late that a tool schema that works in one model API is rejected by another. This tool checks one JSON Schema ... |
| `lora_airtime_calc` | 5 ($0.005) | Computes LoRa time-on-air with the Semtech AN1200.13 formula from payload bytes, spreading factor 6-12 (or all at once to compare), bandw... |
| `mqtt_topic_match` | 5 ($0.005) | Gets MQTT wildcard rules right when an agent configures IoT brokers, bridges, ACLs or rules engines. Give one or more subscription filter... |
| `openapi_request_build` | 5 ($0.005) | The runtime half of agent-to-API plumbing. Give an OpenAPI 3.x document (JSON), an operation (operationId, or 'GET /pets/{petId}') and th... |
| `pagination_helper` | 5 ($0.005) | Four small jobs that every agent that walks a paginated API needs. mode parse_link reads an RFC 8288 Link header into rel=next/prev/first... |
| `rate_limit_headers` | 5 ($0.005) | Reads the rate-limit headers from an API response and tells an agent what to do next. It understands Retry-After (seconds or HTTP date), ... |
| `rate_limit_sim` | 5 ($0.005) | Answers 'what happens if my agent sends requests like this to an API limited like that?'. Choose the algorithm (token_bucket with optiona... |
| `receipt_parse` | 5 ($0.005) | Turns the plain text of a receipt (OCR output, a pasted email, a POS printout) into structured data. It finds the merchant name, the date... |
| `record_map` | 5 ($0.005) | A declarative cleanup step for rows an agent is moving between systems. Give up to 60 records and an ordered list (up to 40) of operation... |
| `records_diff` | 5 ($0.005) | Answers 'what changed between yesterday's export and today's?' for lists of records, the core of sync, reconciliation and audit steps in ... |
| `refund_calc` | 5 ($0.005) | Computes what to refund when a customer returns part of an order. Give the order lines (id, quantity, unit price), the order-level discou... |
| `sensor_calibrate` | 5 ($0.005) | Turns a handful of reference measurements into a calibration an agent or firmware can apply. Mode fit takes 2 to 200 { raw, reference } p... |
| `spend_policy_check` | 5 ($0.005) | A deterministic spending-policy check for an AI agent that is about to pay for something. Give the proposed request (amount, optional cur... |
| `timeseries_resample` | 5 ($0.005) | Prepares sensor, metrics and telemetry data for charts, summaries or LLM context. Give up to 4,000 points as { t, v } objects or [t, v] p... |
| `token_budget_estimate` | 5 ($0.005) | Gives an agent a fast, dependency-free answer to 'will this fit?'. Estimates tokens for plain text (up to 60,000 characters), a chat mess... |
| `uri_template` | 5 ($0.005) | Expands RFC 6570 URI templates, the {...} syntax used by HAL and JSON:API links, GitHub and Atlassian REST APIs and many OpenAPI-adjacent... |
| `http_message_signature_base` | 10 ($0.01) | Builds and checks RFC 9421 HTTP Message Signatures, the scheme behind Web Bot Auth (signed agent and crawler requests) and agent-payment ... |
| `structured_fields_parse` | 5 ($0.005) | Parses an HTTP Structured Field value (RFC 9651, which replaced RFC 8941) into typed JSON, or serializes typed JSON back into a header va... |
| `sse_stream_parse` | 5 ($0.005) | Parses a captured text/event-stream body (Server-Sent Events, WHATWG rules: data/event/id/retry fields, comments, CRLF/CR/LF, multi-line ... |
| `tool_call_normalize` | 10 ($0.01) | Converts tool (function) calls and tool results between the formats agents juggle: OpenAI Chat Completions (tool_calls with JSON-string a... |
| `mcp_initialize_check` | 5 ($0.005) | Checks a Model Context Protocol initialize handshake and says what was negotiated. Give the client's initialize request (or its params) a... |
| `a2a_task_state_check` | 5 ($0.005) | Replays the updates an agent received for Agent2Agent (A2A) tasks and says where each task stands and what to do next. Give Task objects,... |
| `conditional_request_eval` | 5 ($0.005) | Decides what a server must answer to a conditional HTTP request, following RFC 9110 section 13.2.2 in its exact order: If-Match (strong c... |
| `absenteeism_rate_calc` | 5 ($0.005) | Absence rate calculator by group. Enter the working days in the period and up to 30 groups (department or site) with headcount and total ... |
| `ar_collections_priority_calc` | 7 ($0.007) | Collections worklist prioritiser. Enter up to 100 open invoices (customer, invoice number, due date, balance, optional disputed flag and ... |
| `bad_debt_reserve_calc` | 7 ($0.007) | Allowance-for-doubtful-accounts arithmetic from rates you enter. Give up to 12 aging buckets (label, balance, reserve rate in percent) an... |
| `bom_explode_calc` | 8 ($0.008) | Multi-level bill-of-materials explosion. Enter up to 200 BOM lines (parent, component, quantity per parent), demand for up to 20 end item... |
| `burndown_calc` | 7 ($0.007) | Sprint or project burndown comparison. Enter the total points (or hours), start and end dates, optional holidays and daily remaining-work... |
| `carrier_invoice_audit_calc` | 8 ($0.008) | Freight invoice audit against a rate card you supply. Enter rate cards by zone (weight break upper limits and the rate up to each break),... |
| `catalog_completeness_calc` | 7 ($0.007) | Product catalog completeness scorer. Enter up to 100 product records (flat objects), the required field names (up to 30) and optional wei... |
| `category_path_normalize` | 6 ($0.006) | Category path cleaner for catalogs and product feeds. Enter up to 150 breadcrumb paths such as "Home & Garden > Kitchen > Mugs", pick the... |
| `company_name_normalize` | 6 ($0.006) | Normalize up to 150 company names to a matching key and group likely duplicates. For each name it removes accents, lowercases, drops peri... |
| `container_utilization_calc` | 7 ($0.007) | Shipping-container load estimate. Choose a container type (20ft, 40ft, 40ft high-cube or custom volume and payload), enter up to 50 carto... |
| `customer_credit_exposure_calc` | 6 ($0.006) | Credit exposure roll-up for accounts receivable. Enter up to 100 customers with a credit limit you have set, open invoice balance, option... |
| `cycle_count_variance_calc` | 6 ($0.006) | Inventory cycle-count variance report. Enter up to 300 counted items with SKU, system quantity, counted quantity and unit cost, plus a to... |
| `dock_schedule_calc` | 8 ($0.008) | Dock-door schedule for inbound or outbound trucks. Enter up to 60 appointments (id, arrival time HH:MM, duration in minutes, optional car... |
| `duplicate_invoice_detect` | 8 ($0.008) | Duplicate and near-duplicate supplier invoice finder for accounts payable. Enter up to 150 invoices (vendor, invoice number, date, amount... |
| `earned_value_calc` | 6 ($0.006) | Earned value management calculator. Enter the budget at completion (BAC) and either planned value, earned value and actual cost in money,... |
| `edi_x12_parse` | 9 ($0.009) | Parse an ANSI X12 EDI interchange (up to 20,000 characters, one ISA envelope) into JSON. Reads the separators from the fixed-width ISA se... |
| `fixed_width_write` | 6 ($0.006) | Build a fixed-width (positional) text file from rows. Define up to 30 columns (name, width 1 to 200, text, integer or decimal type, align... |
| `gs1_element_parse` | 7 ($0.007) | Parse a GS1 element string (the data in a GS1-128, DataMatrix or QR barcode) into application identifiers. Accepts the human-readable for... |
| `inventory_allocation_calc` | 8 ($0.008) | Stock allocation across open orders. Enter stock per SKU and up to 60 orders (id, optional priority, optional date, up to 20 lines each).... |
| `kanban_card_calc` | 5 ($0.005) | Kanban card count calculator. For up to 30 parts enter daily demand, replenishment lead time in days, units per container and a safety pe... |
| `lead_score_calc` | 6 ($0.006) | Rule-based lead scoring. Enter up to 100 leads, each with flat attributes (up to 30 text, number or true/false values; text up to 200 cha... |
| `milestone_slip_calc` | 6 ($0.006) | Milestone slippage tracker. Enter up to 50 milestones with baseline date, current forecast date and an actual date if finished, plus an a... |
| `onboarding_timeline_calc` | 6 ($0.006) | Onboarding schedule generator. Enter a start date and up to 50 tasks with a day offset from the start (negative for pre-boarding, up to 3... |
| `order_fulfillment_split_calc` | 8 ($0.008) | Order split planner for multi-location fulfilment. Enter up to 50 order lines (SKU and quantity) and up to 10 ship-from locations in prio... |
| `order_metrics_calc` | 6 ($0.006) | E-commerce order metrics from a list of orders. Enter up to 500 orders with net revenue, and optionally units, discount amount, shipping,... |
| `org_hierarchy_report` | 7 ($0.007) | Org chart checker and span-of-control report. Enter up to 300 people with an ID and optional name and manager ID. Returns each person's d... |
| `pay_range_builder_calc` | 6 ($0.006) | Pay-range table builder from a structure you choose. Enter the first grade's midpoint, the number of grades (2 to 20), the percent step b... |
| `pert_estimate_calc` | 6 ($0.006) | Three-point (PERT) estimate calculator. Enter up to 100 tasks with optimistic, most likely and pessimistic durations (or costs) in any on... |
| `pick_wave_plan_calc` | 8 ($0.008) | Pick-wave planner for warehouse order batching. Enter up to 60 orders (id and up to 20 lines of SKU, quantity and optional pick location)... |
| `pipeline_coverage_calc` | 7 ($0.007) | Sales pipeline coverage calculator. Enter up to 200 open opportunities (name, amount, stage, optional close date), the win probability yo... |
| `price_change_impact_calc` | 6 ($0.006) | Price-change scenario calculator. Enter the current price, a proposed price, unit cost, current units per period and an optional variable... |
| `price_ending_calc` | 5 ($0.005) | Price-ending (charm pricing) tool. Enter up to 200 prices and the cents ending you use (default 99, so 12.40 becomes 11.99 or 12.99), and... |
| `quota_attainment_calc` | 7 ($0.007) | Quota attainment report for a sales team. Enter up to 100 reps with name, optional team, quota and closed amount for the period, plus an ... |
| `raci_matrix_check` | 6 ($0.006) | RACI responsibility matrix checker. Enter up to 50 tasks, up to 20 roles and up to 500 assignments (task, role and a code: R responsible,... |
| `recruiting_funnel_calc` | 6 ($0.006) | Hiring funnel arithmetic for a role or team. Enter up to 10 stages in order with the number of candidates at each (for example applied, s... |
| `remittance_advice_generate` | 6 ($0.006) | Remittance advice document builder. Enter the payer, payee, payment details (date, method, reference, 3-letter currency, optional stated ... |
| `repeat_purchase_cohort_calc` | 8 ($0.008) | Repeat-purchase cohort table from order dates. Enter up to 1,000 orders (customer and date, within a 48-month span) and a number of follo... |
| `resource_load_calc` | 8 ($0.008) | Resource loading by week. Enter up to 60 tasks (name, assignee, total hours, start and end dates) and a default weekly capacity (40 hours... |
| `rfm_segment_calc` | 7 ($0.007) | RFM (recency, frequency, monetary) customer segmentation. Enter an as-of date and up to 300 customers with last order date, number of ord... |
| `risk_register_score_calc` | 6 ($0.006) | Risk register scorer. Enter up to 100 risks with probability and impact on a 1 to 5 scale, an optional owner and optional residual probab... |
| `sales_cycle_stats_calc` | 7 ($0.007) | Sales cycle and win-rate statistics from closed deals. Enter up to 500 deals with created date, closed date, amount, outcome (won or lost... |
| `sales_forecast_accuracy_calc` | 6 ($0.006) | Forecast accuracy report. Enter up to 200 forecast and actual pairs (a label such as a rep, product or month, forecast, actual and an opt... |
| `sprint_capacity_calc` | 5 ($0.005) | Sprint capacity planner. Enter the sprint length in working days, up to 30 team members with an allocation percent (default 100) and days... |
| `statement_of_account_calc` | 7 ($0.007) | Customer statement builder. Enter a customer, a statement date, an opening balance and up to 200 transactions (invoice, payment, credit o... |
| `supplier_delivery_performance_calc` | 7 ($0.007) | Supplier on-time and in-full scorecard from receipt lines. Enter up to 300 lines (supplier, promised date, received date, ordered quantit... |
| `tenure_band_report` | 6 ($0.006) | Tenure band summary for a workforce. Enter up to 500 employees with hire dates (and termination dates for leavers), an as-of date and opt... |
| `territory_balance_calc` | 8 ($0.008) | Territory assignment balancer. Enter up to 300 accounts with a potential score (revenue potential or any number) and up to 20 reps with a... |
| `vendor_payment_run_plan` | 8 ($0.008) | Payment-run planner for accounts payable. Enter a payment date, the cash available for the run and up to 100 bills (vendor, invoice numbe... |
| `warehouse_labor_plan_calc` | 6 ($0.006) | Warehouse labor requirement calculator. Enter up to 15 activities (receiving, picking, packing and so on) with daily volume in units and ... |
| `wbs_rollup_calc` | 7 ($0.007) | Work breakdown structure roll-up. Enter up to 200 nodes (id, optional parent, name, optional hours, cost and percent complete). Each node... |
| `agent_trace_check` | 6 ($0.006) | A run-time safety net for autonomous agents and a debugging aid for finished runs. Pass the agent's steps in order (tool name, args, ok f... |
| `auth_header_parse` | 5 ($0.005) | Takes apart the auth headers an agent sees or sends. authorization: an Authorization request header value is classified (Basic, Bearer, D... |
| `aws_sigv4_sign` | 8 ($0.008) | Signs an HTTP request with AWS Signature Version 4 using the credentials you supply, so an agent can call an AWS or SigV4-compatible endp... |
| `chat_transcript_check` | 6 ($0.006) | Catches the errors that make a chat API call fail with a 400 before you spend tokens on it. Pass the messages array and the provider shap... |
| `classification_metrics` | 5 ($0.005) | Evaluates a labeller or classifier, for example an LLM that tags tickets, routes intents or flags content, against ground truth. Pass y_t... |
| `client_ip_resolve` | 5 ($0.005) | Works out which address in an X-Forwarded-For or Forwarded chain is the real client, safely. The rule is applied from the right: the conn... |
| `content_digest_calc` | 6 ($0.006) | Computes and verifies the HTTP Digest Fields from RFC 9530 that HTTP message signatures, signed webhooks and agent-to-merchant calls rely... |
| `content_disposition_tool` | 5 ($0.005) | Three jobs around downloaded or uploaded file names. header: parses a Content-Disposition value (inline, attachment, form-data), reads qu... |
| `content_negotiate` | 5 ($0.005) | Parses an Accept, Accept-Language, Accept-Encoding or Accept-Charset request header into ranked preferences (q-values, parameters, invali... |
| `file_magic_detect` | 5 ($0.005) | Tells an agent what a file really is before it opens, parses or stores it. Pass the first bytes (16 are enough for most formats; up to 51... |
| `http_cache_freshness_calc` | 6 ($0.006) | Answers 'can I reuse this cached HTTP response, and for how long?' the way RFC 9111 does. Give the response headers (Cache-Control, Age, ... |
| `http_range_calc` | 5 ($0.005) | Does the arithmetic behind partial downloads, resumable transfers and video seeking. Give the Range request header and the full size of t... |
| `http_retry_decision` | 5 ($0.005) | Gives an agent a safe, explainable answer to 'should I call this API again?'. Provide the method and either the HTTP status received or t... |
| `json_match_score` | 6 ($0.006) | The eval step for structured extraction: compare the JSON an LLM or API returned (actual) with the answer you expected and get a 0 to 1 s... |
| `jwt_policy_check` | 6 ($0.006) | Answers 'would my policy accept this token?' for an agent or gateway that already holds a JWT or its claims. Give the compact token (or c... |
| `llm_batch_jsonl_check` | 8 ($0.008) | Catches the mistakes that make a batch job fail or lose rows, before you upload, and reconciles the results after. Paste the request JSON... |
| `llm_cost_calc` | 6 ($0.006) | Computes what LLM calls cost from the token counts in API usage objects and the per-million-token prices you supply (so it never goes sta... |
| `llm_output_extract` | 5 ($0.005) | Turns messy model output into usable pieces so an agent pipeline does not depend on a model following format instructions exactly. It fin... |
| `oauth_request_check` | 6 ($0.006) | Three small checks for agents and MCP clients that run OAuth flows. authorize_request (default): lint the parameters of an authorization ... |
| `prompt_injection_scan` | 8 ($0.008) | Heuristic (pattern rules, no model call). A pre-flight check for content an agent is about to read: web pages, emails, documents, search ... |
| `prompt_template_vars` | 5 ($0.005) | A safe, code-free templating step for LLM pipelines. Give a prompt template and, optionally, the variables. Without variables it lists ev... |
| `quote_verify` | 6 ($0.006) | A hallucination guard for answers that cite documents. Give the source text (up to 20,000 characters) and up to 12 quotes the model claim... |
| `security_headers_audit` | 6 ($0.006) | Paste the response headers of a page or API (curl -i output, a header block, or name/value pairs) and get a weighted score, a letter grad... |
| `ssrf_url_check` | 6 ($0.006) | Before an agent fetches a URL that came from a user, a web page or a model, run it through this check. It parses the URL with the WHATWG ... |
| `text_eval_metrics` | 6 ($0.006) | Scores model answers against references for regression tests, prompt A/B comparisons and eval harnesses. Give up to 10 pairs, each with a... |
| `analog_scale_calc` | 5 ($0.005) | The arithmetic around analog instrumentation and microcontroller inputs. mode loop_4_20 scales a current signal to engineering units over... |
| `batch_split_plan` | 5 ($0.005) | Plans how to cut a long list of work into API-sized batches. Give items (strings, or { id, tokens, bytes, text } objects: tokens and byte... |
| `bitfield_codec` | 6 ($0.006) | Unpacks and builds the packed binary data that sensors, radios and register maps use. Describe the layout as fields [{ name, offset, bits... |
| `ble_adv_parse` | 6 ($0.006) | Decodes the raw advertising or scan-response payload that a BLE scanner, gateway or sniffer log gives you. Give hex (spaces, colons and 0... |
| `bm25_rank` | 6 ($0.006) | Lightweight lexical retrieval for agents that have a handful of candidate passages and no vector store. Give a query and up to 100 passag... |
| `cayenne_lpp_codec` | 5 ($0.005) | Reads and builds Cayenne Low Power Payload, the compact channel-type-value format used by many LoRaWAN and IoT sensor nodes and by The Th... |
| `changepoint_detect` | 7 ($0.007) | Answers 'when did this metric change?' for monitoring, A/B checks and sensor drift. Give values (8 to 2,000 numbers in time order, option... |
| `circuit_breaker_sim` | 6 ($0.006) | Tune a circuit breaker (or explain why one tripped) from a recorded call history. Give results as a string such as 'SSSFFFFFSSSS' (S succ... |
| `energy_usage_calc` | 8 ($0.008) | Turns meter data into usable numbers for energy dashboards, solar and EV monitoring and utility-bill checks. Give cumulative readings [{ ... |
| `fx_cross_rate_calc` | 6 ($0.006) | Converts money and derives cross rates exactly (arbitrary-precision rational arithmetic, so no floating-point drift) from rates you suppl... |
| `gps_track_summary` | 8 ($0.008) | Summarises a recorded track from a tracker, phone or vehicle: up to 1,500 fixes { lat, lon, t, alt? } in time order (t is epoch seconds o... |
| `interval_tools` | 6 ($0.006) | Set algebra on ranges, for scheduling, availability, billing periods, rate-limit windows and log time spans. Give intervals as { start, e... |
| `j1939_id_decode` | 5 ($0.005) | Makes sense of the 29-bit identifiers on a heavy-vehicle CAN bus (trucks, buses, engines, generators, agricultural and marine equipment).... |
| `markdown_extract` | 6 ($0.006) | Turns a Markdown document (40,000 characters, 4,000 lines) into data an agent can act on without writing a parser. Returns the YAML-style... |
| `modbus_rtu_codec` | 6 ($0.006) | Builds and checks Modbus RTU frames for agents talking to PLCs, meters, inverters and other serial or TCP-bridged devices. mode encode ta... |
| `pid_tune_calc` | 8 ($0.008) | Gives starting gains for P, PI and PID controllers from the standard published tuning rules. method closed_loop_zn takes the ultimate gai... |
| `postal_code_check` | 5 ($0.005) | Format validation for the address-form and checkout steps of agent workflows. Give country (ISO 3166-1 alpha-2) and postal_code and get v... |
| `record_pseudonymize` | 8 ($0.008) | Strips direct identifiers from JSON records before they are sent to a model, a log or an analytics sink. Give up to 50 records and rules ... |
| `rf_link_budget_calc` | 6 ($0.006) | Engineering arithmetic for planning or sanity-checking a radio link. Give frequency_mhz and tx_power_dbm, plus the antenna gains (dBi), c... |
| `serial_framing_codec` | 5 ($0.005) | Handles the framing layer that sits between raw bytes and packets on serial links. protocol cobs is Consistent Overhead Byte Stuffing: en... |
| `signal_filter` | 6 ($0.006) | Cleans a noisy series of readings (temperature, pressure, battery voltage, accelerometer axis, latency) so that downstream rules or model... |
| `state_machine_check` | 6 ($0.006) | Sanity-checks a workflow or lifecycle definition before an agent relies on it (order status, ticket states, approval flows, agent task gr... |
| `temperature_sensor_calc` | 6 ($0.006) | Converts raw sensor measurements to temperature the way firmware does, so an agent can check a reading, a calibration or a wiring assumpt... |
| `vector_similarity` | 6 ($0.006) | Does the vector math for retrieval and clustering steps in an agent pipeline once you already have embeddings. Pass a query vector and up... |
| `keccak256_hash` | 5 ($0.005) | Computes the Keccak-256 hash Ethereum uses for addresses, function selectors, event topics and storage slots, or standard NIST SHA3-256, ... |
| `evm_function_selector` | 5 ($0.005) | Turns a Solidity signature into its canonical form and Keccak-256 identifiers. Accepts 'transfer(address,uint256)', 'function transfer(ad... |
| `evm_abi_codec` | 7 ($0.007) | Encodes values to ABI hex or decodes ABI hex back to values for a list of Solidity types (uintN, intN, address, bool, bytesN, bytes, stri... |
| `ens_namehash` | 5 ($0.005) | Computes the ENS namehash (EIP-137), the labelhash of each label and the DNS wire encoding for up to 50 names such as vitalik.eth. Names ... |
| `rlp_codec` | 5 ($0.005) | Encodes nested arrays of items to RLP hex, or decodes RLP hex to nested arrays of 0x hex byte strings. For encode, a string starting 0x w... |
| `evm_tx_decode` | 7 ($0.007) | Decodes the hex of a raw signed transaction (type 0 legacy with EIP-155 chain id, type 1, type 2, type 3 blob). Returns the transaction h... |
| `eip712_hash` | 8 ($0.008) | Takes standard EIP-712 typed data JSON (types, primaryType, domain, message) and returns the encoded type string, type hash, domain separ... |
| `evm_gas_cost_calc` | 5 ($0.005) | Computes the real fee of an Ethereum-style transaction from gas used and either a legacy gas price or EIP-1559 fields. The effective gas ... |
| `merkle_tree` | 8 ($0.008) | Builds a Merkle tree over up to 256 leaves (text or 0x hex) and returns the root plus inclusion proofs for chosen leaf indexes, or verifi... |
| `hash_chain_audit` | 7 ($0.007) | Builds a SHA-256 hash chain over up to 500 log entries (each hash = SHA-256 of the previous hash, a newline and the canonical JSON of the... |
| `uuid_namespace_generate` | 5 ($0.005) | Generates name-based UUID v5 identifiers (RFC 4122/9562): the same namespace and name always give the same UUID, so agents can create sta... |
| `jwk_thumbprint` | 6 ($0.006) | Computes the RFC 7638 JSON Web Key thumbprint of a public JWK: required members only, sorted, compact JSON, then SHA-256 (or SHA-384/512)... |
| `signature_verify` | 8 ($0.008) | Checks a digital signature over a message with WebCrypto. Algorithms: ed25519, es256 (ECDSA P-256 SHA-256, raw r//s or DER signature), rs... |
| `cvss_calc` | 8 ($0.008) | Parses a CVSS vector such as CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H and computes the base score, temporal score (E, RL, RC), enviro... |
| `purl_parse` | 5 ($0.005) | Parses a package URL such as pkg:npm/%40scope/name@1.2.3?arch=x86#sub/path into type, namespace, name, version, qualifiers and subpath wi... |
| `spdx_expression` | 6 ($0.006) | Parses an SPDX license expression such as '(MIT OR Apache-2.0) AND BSD-3-Clause' or 'GPL-2.0-only WITH Classpath-exception-2.0', validate... |
| `docker_ref_parse` | 5 ($0.005) | Splits image references like nginx, ghcr.io/org/app:1.2 or registry:5000/a/b@sha256:... into registry, repository, tag and digest using t... |
| `git_url_parse` | 5 ($0.005) | Parses git remotes such as git@github.com:org/repo.git, https://user@host/group/sub/repo.git or ssh://git@host:2222/org/repo into protoco... |
| `k8s_quantity` | 5 ($0.005) | Parses Kubernetes quantities (500m, 0.5, 2 for CPU; 128Mi, 1Gi, 1G, 129e6 for memory) into exact millicores or bytes, converts to canonic... |
| `smtp_bounce_classify` | 6 ($0.006) | Reads an SMTP reply or a bounce (DSN) text, extracts the basic code (550) and the enhanced status code (5.1.1), explains both and classif... |
| `openapi_diff` | 10 ($0.01) | Compares an old and a new OpenAPI 3.x document (JSON) and lists breaking and non-breaking changes the way API governance tools do: remove... |
| `graphql_query_analyze` | 7 ($0.007) | Parses a GraphQL document (queries, mutations, subscriptions and fragments, no schema needed) and reports operations, maximum selection d... |
| `proto_schema_parse` | 8 ($0.008) | Parses a .proto file (proto2 or proto3) into JSON: syntax, package, imports, options, messages (nested, oneof, map, repeated, optional, r... |
| `sql_risk_lint` | 6 ($0.006) | Statically reviews SQL (any dialect) before an agent runs it: UPDATE or DELETE without WHERE, DROP/TRUNCATE, ALTER ... DROP COLUMN, GRANT... |
| `dns_zone_parse` | 7 ($0.007) | Parses a DNS zone file (BIND format with $ORIGIN, $TTL, parentheses continuation, relative names, A, AAAA, CNAME, MX, NS, TXT, SRV, CAA, ... |
| `well_known_port_lookup` | 5 ($0.005) | Looks up ports or service names in a table of about 110 well-known and common service ports (SSH, SMTP, DNS, HTTPS, databases, brokers, K... |
| `dmarc_report_parse` | 8 ($0.008) | Parses a DMARC aggregate report XML (as received at your rua address) into reporter, report id, date range, published policy, a per-sourc... |
| `security_txt_validate` | 5 ($0.005) | Validates the text of a /.well-known/security.txt file against RFC 9116: required Contact (mailto, https or tel URI) and Expires (RFC 333... |
| `ads_txt_validate` | 5 ($0.005) | Validates ads.txt or app-ads.txt content: each record must be domain, account id, DIRECT or RESELLER and an optional 16-hex-character cer... |
| `web_manifest_check` | 6 ($0.006) | Validates a web app manifest (manifest.webmanifest JSON): name or short_name, start_url, scope, display mode, orientation, theme and back... |
| `hreflang_check` | 8 ($0.008) | Audits hreflang annotations for a set of pages. Give each page URL and its alternates; the tool validates each code (ISO 639-1 language w... |
| `jsonld_validate` | 7 ($0.007) | Validates JSON-LD (single object, @graph or array) against the required and recommended properties of 20 common schema.org types used for... |
| `rss_atom_parse` | 7 ($0.007) | Parses an RSS 2.0, Atom 1.0 or RSS 1.0 feed text into channel metadata and up to 200 items (title, link, id/guid, date normalized to ISO ... |
| `opml_parse` | 5 ($0.005) | Parses an OPML subscription list (from a feed reader or podcast app) into a flat list of feeds with their folder path, title, feed URL (x... |
| `vcard_parse` | 6 ($0.006) | Parses vCard text with one or many contacts into structured JSON: formatted name, structured name, organization, title, emails, phones, a... |
| `geojson_stats` | 8 ($0.008) | Validates a GeoJSON object (RFC 7946: FeatureCollection, Feature, geometries, GeometryCollection) and reports feature counts by geometry ... |
| `wkt_convert` | 6 ($0.006) | Converts Well-Known Text geometries (POINT, LINESTRING, POLYGON, MULTIPOINT, MULTILINESTRING, MULTIPOLYGON, GEOMETRYCOLLECTION, EMPTY, Z/... |
| `polyline_codec` | 5 ($0.005) | Encodes a list of latitude/longitude pairs into the Google encoded polyline format (precision 5 for Google Maps and OSRM default, precisi... |
| `plus_code_codec` | 6 ($0.006) | Converts latitude and longitude to an Open Location Code (Plus Code) of 2 to 15 digits, or decodes a full Plus Code to its bounding box, ... |
| `consistent_hash_ring` | 7 ($0.007) | Assigns keys to nodes using a consistent-hash ring with virtual nodes, rendezvous (highest random weight) hashing or jump consistent hash... |
| `lru_cache_sim` | 7 ($0.007) | Replays a sequence of cache keys through LRU, LFU, FIFO, CLOCK and the offline-optimal Belady policy for a given capacity (or several cap... |
| `crdt_merge` | 7 ($0.007) | Merges replica states of common conflict-free replicated data types and returns the converged value: g_counter (per-replica maxima), pn_c... |
| `json_stats` | 6 ($0.006) | Profiles a JSON document: total size in bytes, maximum depth, node counts by type, number of objects, arrays and keys, the most frequent ... |
| `punycode_codec` | 5 ($0.005) | Converts internationalized domain names between Unicode and ASCII (xn--) form using RFC 3492 Punycode per label, for up to 100 domains. L... |
| `csv_sniff_dialect` | 6 ($0.006) | Detects how a delimited text file is formatted before you parse it: delimiter (comma, semicolon, tab, pipe, colon), quote character, line... |
| `xml_xpath_query` | 8 ($0.008) | Runs XPath expressions against XML text without a server: absolute and descendant paths (/a/b, //b), wildcard, attribute selection (@id),... |
| `properties_convert` | 5 ($0.005) | Converts Java .properties text (key=value, key:value, # and ! comments, line continuation with backslash, \uXXXX and escapes) to JSON, op... |
| `systemd_unit_lint` | 6 ($0.006) | Parses a systemd .service, .timer or .socket unit and flags common mistakes: missing ExecStart, Type mismatches, Restart without RestartS... |
| `nginx_conf_parse` | 8 ($0.008) | Parses an nginx.conf (nested blocks, directives, quoted values, include lines, comments) into a tree and extracts servers with listen por... |
| `editorconfig_resolve` | 5 ($0.005) | Given the text of an .editorconfig file and a list of file paths, computes the effective properties (indent_style, indent_size, tab_width... |
| `annuity_solver` | 6 ($0.006) | Solves the standard time-value-of-money equation pv*(1+r)^n + pmt*(1+r*type)*((1+r)^n-1)/r + fv = 0 for whichever one of pv, fv, pmt, n o... |
| `effective_rate_convert` | 5 ($0.005) | Converts between nominal annual rate (APR) with any compounding frequency, effective annual rate (EAR/APY), the per-period rate, the cont... |
| `wacc_calc` | 5 ($0.005) | Computes WACC from market value of equity, debt and optional preferred stock, their costs and the tax rate, with the weight of each compo... |
| `capm_calc` | 6 ($0.006) | Calculates the CAPM expected return rf + beta*(Rm - rf) from a beta you give, or estimates beta, annualized alpha, correlation and R-squa... |
| `dcf_valuation` | 8 ($0.008) | Values a business from explicit free cash flow forecasts: discounts each year (end-year or mid-year), adds a terminal value from a perpet... |
| `ddm_valuation` | 5 ($0.005) | Values a stock from dividends: single-stage Gordon growth (D1/(r-g)), two-stage (a high-growth period then stable growth), or solves the ... |
| `dupont_analysis` | 5 ($0.005) | Breaks return on equity into its drivers. Three-step: net margin x asset turnover x equity multiplier. Five-step (give pretax income, EBI... |
| `altman_z_calc` | 5 ($0.005) | Computes the Altman bankruptcy-risk Z-score from balance sheet and income ratios with the original public-manufacturing model, the Z' pri... |
| `piotroski_f_score` | 6 ($0.006) | Scores a company 0 to 9 on the nine Piotroski signals using current and prior year figures: positive net income, positive operating cash ... |
| `yield_curve_interp` | 5 ($0.005) | Given a set of (maturity in years, zero rate in percent) points, interpolates the zero rate at requested maturities by linear or log-line... |
| `fx_forward_calc` | 5 ($0.005) | Computes the theoretical forward exchange rate from spot and the two interest rates (covered interest parity, simple or compounded, with ... |
| `twr_mwr_calc` | 6 ($0.006) | Calculates a portfolio's time-weighted return by chaining sub-period returns around external cash flows, and the money-weighted return (i... |
| `risk_return_stats` | 6 ($0.006) | From periodic returns computes total and annualized return, volatility, Sharpe, Sortino, maximum drawdown with its length, Calmar, best/w... |
| `var_cvar_calc` | 6 ($0.006) | Estimates VaR and CVaR (expected shortfall) at 90/95/99% from a return history using historical simulation, the normal (variance-covarian... |
| `portfolio_stats` | 7 ($0.007) | From asset weights, expected returns and either a covariance matrix or volatilities plus a correlation matrix, computes portfolio expecte... |
| `kelly_calc` | 4 ($0.004) | Computes the Kelly fraction for a binary bet (win probability, payout odds), for a list of discrete outcomes with probabilities (numeric ... |
| `day_count_calc` | 5 ($0.005) | Computes the year fraction and day count between two dates for the standard conventions (30/360 US, 30E/360 Eurobond, ACT/360, ACT/365 Fi... |
| `cap_table_round` | 8 ($0.008) | Models a priced equity round on an existing cap table. Give holders and shares, the pre-money valuation and investment (or post-money and... |
| `safe_conversion_calc` | 7 ($0.007) | Computes how SAFEs or convertible notes convert at a priced round: the conversion price under the valuation cap and the discount (the low... |
| `vesting_schedule_calc` | 4 ($0.004) | Builds a vesting schedule from a grant date, total shares, vesting length, cliff and cadence (monthly, quarterly, annual), optionally wit... |
| `runway_calc` | 4 ($0.004) | Computes net burn and runway from cash on hand and monthly revenue and expenses, projecting month by month with optional revenue growth a... |
| `journal_entry_validate` | 5 ($0.005) | Validates double-entry journal entries: each entry's debits must equal its credits (to the cent), amounts must be positive, accounts must... |
| `fx_triangular_arbitrage` | 5 ($0.005) | Given a table of quoted exchange rates (bid/ask or mid) it finds every 3-currency cycle, computes the round-trip multiplier after per-leg... |
| `lease_vs_buy_calc` | 6 ($0.006) | Compares leasing against buying with a loan or cash: monthly payments, total cash out, residual or resale value, tax effects (optional) a... |
| `real_return_calc` | 3 ($0.003) | Converts nominal return to real return with the exact Fisher equation, adjusts for tax on gains/interest and fees, computes the purchasin... |
| `loan_affordability_calc` | 5 ($0.005) | Computes the maximum loan principal and purchase price from gross income, existing monthly debt payments, rate, term, down payment, prope... |
| `option_payoff_calc` | 5 ($0.005) | Builds the expiry payoff of any combination of long/short calls, puts and stock legs (covered calls, spreads, straddles, strangles, condo... |
| `working_capital_cycle` | 4 ($0.004) | Computes days sales outstanding, days inventory outstanding, days payables outstanding and the cash conversion cycle from receivables, in... |
| `country_lookup` | 3 ($0.003) | Looks up countries by ISO 3166-1 alpha-2, alpha-3, numeric code, calling code or (partial, accent-insensitive) name, up to 50 queries at ... |
| `currency_lookup` | 3 ($0.003) | Looks up currencies by alphabetic code, numeric code or name and returns the ISO 4217 code, numeric code, name and the number of minor-un... |
| `bcp47_tool` | 3 ($0.003) | Parses language tags (en-US, zh-Hant-TW, sr-Latn-RS, es-419), checks well-formedness per RFC 5646 and that the language, script and regio... |
| `incoterms_lookup` | 2 ($0.002) | Returns the Incoterms 2020 rule(s) you ask for, or a comparison of all eleven (EXW, FCA, CPT, CIP, DAP, DPU, DDP, FAS, FOB, CFR, CIF) wit... |
| `hs_code_check` | 4 ($0.004) | Validates a Harmonized System tariff code (accepts 2, 4, 6, 8, 10 digits with dots or spaces), identifies the HS section and chapter titl... |
| `mcc_lookup` | 2 ($0.002) | Looks up ISO 18245 merchant category codes (the 4-digit codes used by card networks) by code or by keyword in the description, and tells ... |
| `industry_code_lookup` | 2 ($0.002) | Looks up NAICS 2022 two-digit sectors and ISIC Rev.4 sections by code or keyword and crosswalks the NAICS sector to its ISIC section(s). ... |
| `fix_message_parse` | 5 ($0.005) | Parses raw FIX (tag=value, SOH, ^A or / separated) messages: lists every field with the standard tag name and decoded enum meaning (side,... |
| `ofx_parse` | 5 ($0.005) | Parses Open Financial Exchange downloads (.ofx, .qfx) from banks and card issuers in either the older SGML or newer XML form: account (ba... |
| `qif_parse` | 3 ($0.003) | Parses QIF exports (!Type:Bank, CCard, Cash, Oth A/L, Invst): date (including the MM/DD'YY and DD/MM/YYYY variants, auto-detecting day-fi... |
| `edifact_parse` | 6 ($0.006) | Parses a UN/EDIFACT interchange: honours the UNA service string advice (separators and release character), splits segments, data elements... |
| `mrz_parse` | 5 ($0.005) | Parses the machine readable zone of passports (2 lines of 44), ID cards (3x30 TD1, 2x36 TD2): document type, issuing state, surname and g... |
| `vin_decode` | 4 ($0.004) | Validates a 17-character Vehicle Identification Number (no I, O or Q), verifies the North American check digit (position 9, weights per 4... |
| `business_tax_id_check` | 6 ($0.006) | Validates company and individual tax identification numbers by format and check digit without contacting any registry: GB VAT, DE USt-IdN... |
| `check_digit_calc` | 3 ($0.003) | Calculates the check digit(s) for a body of digits or verifies a full number, for Luhn, Verhoeff, Damm, GS1 mod 10 (EAN-13, UPC-A, GTIN-1... |
| `swift_charset_clean` | 3 ($0.003) | Converts free text (names, addresses, remittance info) to the restricted SWIFT MT 'X' and SEPA character set (a-z A-Z 0-9 / - ? : ( ) . ,... |
| `scholarly_id_check` | 3 ($0.003) | Detects and validates ISBN-10 and ISBN-13 (with conversion between them and the correct hyphen-free forms), ISSN (8 characters, mod 11), ... |
| `contribution_margin_mix` | 5 ($0.005) | Takes each product's price, variable cost and expected unit volume (or mix share) plus total fixed costs and computes per-product and wei... |
| `interest_accrual_schedule` | 6 ($0.006) | Computes the interest accrued over a date range on a principal with one or more rate periods (a rate that changes on given dates), under ... |
| `payment_allocate` | 5 ($0.005) | Applies one incoming payment to open items using a rule: oldest first (FIFO by due date), newest first, largest first, smallest first, pr... |
| `expected_credit_loss_calc` | 7 ($0.007) | Computes expected credit loss for exposures from probability of default, loss given default and exposure at default, discounted at the ef... |
| `debt_payoff_plan` | 6 ($0.006) | Compares paying off multiple debts by the avalanche (highest rate first), snowball (smallest balance first) or your own order given each ... |
| `ranking_metrics` | 5 ($0.005) | Evaluates ranked results for search, recommenders and RAG retrieval. For each query give the relevance grades of the returned items in ra... |
| `calibration_ece` | 5 ($0.005) | Measures how well predicted probabilities match outcomes: expected and maximum calibration error over equal-width or equal-count bins, Br... |
| `roc_auc_curve` | 5 ($0.005) | From classifier scores and binary labels computes ROC AUC (exact, tie-aware Mann-Whitney), average precision (PR AUC), the ROC and PR cur... |
| `kappa_agreement` | 6 ($0.006) | Measures how much annotators agree beyond chance. Cohen's kappa (two raters, plain and linear/quadratic weighted for ordinal labels) from... |
| `bootstrap_ci` | 6 ($0.006) | Resamples your data with replacement (deterministic, seeded) to build percentile and basic bootstrap confidence intervals and the standar... |
| `correlation_matrix` | 5 ($0.005) | Computes the pairwise correlation matrix for up to 15 named columns (up to 2,000 rows) using Pearson, Spearman rank or Kendall tau-b, wit... |
| `ols_regression` | 8 ($0.008) | Fits an ordinary least squares model y = b0 + b1 x1 + ... for up to 10 predictors and 2,000 rows: coefficients with standard errors, t st... |
| `kmeans_cluster` | 7 ($0.007) | Clusters up to 500 points in up to 8 dimensions into k groups using seeded k-means++ initialization and Lloyd iterations: assignments, ce... |
| `pca_basic` | 7 ($0.007) | Runs PCA on up to 500 rows and 10 numeric columns: centers (and optionally standardizes) the data, eigen-decomposes the covariance or cor... |
| `distribution_calc` | 4 ($0.004) | Evaluates normal, Student t, chi-square, F, exponential, uniform, gamma, beta, binomial, Poisson and geometric distributions: density or ... |
| `combinatorics_calc` | 3 ($0.003) | Computes exact big-integer results (not floating point) for n!, permutations nPr, combinations nCr, combinations with repetition, multino... |
| `dice_probability` | 4 ($0.004) | Parses tabletop dice notation (3d6+2, 4d6kh3, 2d20kh1 for advantage, 2d20kl1 for disadvantage, d100, 1d8+1d6+3) and returns the exact pro... |
| `survey_sample_size` | 4 ($0.004) | Calculates the sample size for estimating a proportion or a mean to a margin of error at your confidence level (with finite population co... |
| `curve_fit` | 6 ($0.006) | Fits y = f(x) to your points with linear, quadratic, cubic, polynomial (degree up to 6), exponential (a*e^(bx)), power (a*x^b) or logarit... |
| `knapsack_solve` | 5 ($0.005) | Finds the best set of items for a weight (or budget, time, space) limit by exact dynamic programming: each item has a weight, a value and... |
| `bin_pack_solve` | 5 ($0.005) | Packs items of given sizes into the fewest bins of a fixed capacity using first-fit decreasing, best-fit decreasing and next-fit, returns... |
| `hungarian_assign` | 6 ($0.006) | Solves the assignment problem exactly for a cost or profit matrix up to 60x60 (rectangular allowed): who does which task so the total cos... |
| `lp_simplex_solve` | 8 ($0.008) | Solves linear programs with up to 20 variables and 30 constraints (variables >= 0) using a two-phase simplex method with Bland's rule: re... |
| `tsp_heuristic` | 6 ($0.006) | Finds a short round trip (or open path) through up to 80 stops: exact (Held-Karp) for 12 or fewer stops, otherwise nearest-neighbour foll... |
| `cutting_stock_1d` | 6 ($0.006) | Plans how to cut required piece lengths (with quantities) from stock bars of one length, accounting for saw kerf: first-fit-decreasing an... |
| `interval_schedule_solve` | 5 ($0.005) | Solves four classic interval problems on up to 500 time ranges (numbers or ISO date-times): choose the non-overlapping subset with maximu... |
| `reliability_calc` | 5 ($0.005) | Converts between availability and downtime (the 'nines': 99.9% = 8.76 hours a year), computes availability from MTBF and MTTR, and system... |
| `apdex_calc` | 3 ($0.003) | Computes the Apdex score (satisfied up to T, tolerating up to 4T, frustrated above) from a list of response times, the rating band (excel... |
| `slo_burn_rate` | 5 ($0.005) | Turns an SLO target (e.g. 99.9% over 30 days) and observed good/total events or error rates into the error budget, the burn rate (how man... |
| `latency_histogram_merge` | 6 ($0.006) | Merges cumulative histogram buckets (le, count) from many instances or time slices, adds them bucket-wise (same boundaries) and estimates... |
| `capacity_headroom` | 5 ($0.005) | From current utilization, a growth rate (compound percent per month, or linear units per month) and a safe ceiling, computes the months u... |
| `amdahl_gustafson` | 3 ($0.003) | Computes the speedup limit from the parallel fraction p and processor count n by Amdahl's law (fixed workload) and by Gustafson's law (sc... |
| `bandwidth_transfer_time` | 4 ($0.004) | Computes how long a file or backup takes over a link (bits per second with protocol overhead and utilization), the bandwidth needed to mo... |
| `queueing_models` | 6 ($0.006) | Computes steady-state metrics for common queues from arrival rate and service rate: utilization, probability the system is empty, average... |
| `ohms_law` | 2 ($0.002) | Give any two of voltage, current, resistance and power and get the other two (V=IR, P=VI, P=I²R, P=V²/R), with the unit prefixes spelled ... |
| `voltage_divider` | 3 ($0.003) | Computes the output of a resistor divider (Vout = Vin x R2/(R1+R2)), the effect of a load resistance, the divider current and power, or f... |
| `rc_filter` | 4 ($0.004) | For RC and RL low-pass or high-pass filters computes the -3 dB cutoff frequency, time constant, 10-90% rise time, and the gain (dB and ra... |
| `led_resistor` | 2 ($0.002) | Computes the current-limiting resistor for an LED from the supply voltage, LED forward voltage and desired current: exact value, nearest ... |
| `awg_wire` | 4 ($0.004) | Converts American Wire Gauge to diameter and cross-section (mm and mils, mm²), finds the AWG for a diameter or area, and computes copper ... |
| `resistor_code` | 3 ($0.003) | Decodes 4-, 5- and 6-band resistor colour codes to ohms, tolerance and temperature coefficient, encodes a value to its colour bands (4 or... |
| `timer_555_calc` | 4 ($0.004) | Computes the output of a classic 555 / NE555 / LM555 timer circuit: astable (R1, R2, C gives frequency, high and low times and duty cycle... |
| `pcb_trace_width` | 4 ($0.004) | Calculates the minimum trace width for a current and allowed temperature rise using the IPC-2221 formula (external and internal layers, a... |
| `print_dpi_calc` | 3 ($0.003) | Converts between pixels, inches, millimetres and DPI: the pixels you need for a print size (A-series, Letter, photo sizes or custom) at a... |
| `palette_generate` | 4 ($0.004) | From one base hex colour builds colour-harmony sets (complementary, analogous, triadic, tetradic, split-complementary, monochromatic) and... |
| `color_mix` | 3 ($0.003) | Mixes two or more hex colours with weights in sRGB (what most tools do), linear light (physically correct light mixing) or OKLab (percept... |
| `sentence_split` | 2 ($0.002) | Splits text into sentences without breaking on abbreviations (Dr., e.g., U.S., p.m.), decimals (3.14), ellipses, initials, URLs and closi... |
| `ngram_top` | 3 ($0.003) | Counts the most frequent words, bigrams, trigrams (up to 4-grams) or character n-grams in a text, with optional stop-word removal, case f... |
| `near_duplicate_cluster` | 7 ($0.007) | Finds near-duplicate documents in a batch (up to 100 texts, 20,000 characters each): word or character shingles, exact Jaccard similarity... |
| `text_diff` | 4 ($0.004) | Compares two texts and returns the exact differences by line, word or character using a longest-common-subsequence algorithm: a unified d... |
| `network_flow_solve` | 7 ($0.007) | Solves flow problems on a directed network you provide (up to 200 nodes and 2,000 edges): maximum flow from source to sink with the flow ... |
| `lens_dof_calc` | 3 ($0.003) | Computes depth of field (near and far limits, total DOF, in-focus fractions), hyperfocal distance, and horizontal, vertical and diagonal ... |
| `photo_exposure_calc` | 2 ($0.002) | Computes exposure value from aperture, shutter speed and ISO, solves for the missing one of aperture, shutter or ISO to hit a target EV, ... |
| `easter_feast_dates` | 2 ($0.002) | Computes Western (Gregorian) and Eastern Orthodox Easter and every date that moves with it: Mardi Gras, Ash Wednesday, Palm Sunday, Maund... |
| `age_calc` | 2 ($0.002) | Calculates exact age from a birth date to any date (default today): years, months and days with month-end clamping, total months, weeks a... |
| `epoch_convert` | 2 ($0.002) | Converts one timestamp between Unix seconds/ms/us/ns, Windows FILETIME, WebKit/Chrome microseconds, NTP seconds, .NET ticks, Apple Cocoa ... |
| `nato_phonetic` | 1 ($0.001) | Spells text letter by letter with the NATO/ICAO phonetic alphabet (or the older LAPD/APCO alphabet) including digits with the ICAO radio ... |
| `plural_inflect` | 1 ($0.001) | Pluralizes or singularizes up to 200 English nouns with a built-in table of about 150 irregular and uncountable words (children, cacti, a... |
| `title_case_smart` | 1 ($0.001) | Converts headlines and titles to AP, Chicago, APA or MLA title case (or sentence case): keeps small words lowercase except first, last an... |
| `emoji_extract` | 1 ($0.001) | Finds every emoji in a text using grapheme segmentation, so ZWJ families, skin-tone modifiers, flags (decoded to country codes) and keyca... |
| `wordplay_check` | 1 ($0.001) | Checks a text or a pair or group of texts for palindromes (ignoring case, spaces and punctuation), anagrams (two texts, or groups within ... |
| `text_entropy_huffman` | 3 ($0.003) | Computes Shannon entropy (bits per symbol) of a text by character or UTF-8 byte (or from a symbol frequency map), the theoretical minimum... |
| `seeded_shuffle_sample` | 2 ($0.002) | Uses a seeded generator so the same seed always gives the same result: shuffle a list, draw k items without replacement, draw with replac... |
| `secret_santa_draw` | 3 ($0.003) | Assigns each participant someone to give a gift to, reproducibly from a seed: nobody draws themselves, optional exclusion pairs (partners... |
| `team_balance_split` | 3 ($0.003) | Splits players into 2 to 20 teams so the total skill is as even as possible: snake draft followed by pairwise swap optimization, reproduc... |
| `ieee754_decode` | 2 ($0.002) | Shows exactly how a number is stored in binary16 (half), bfloat16, binary32 (float) or binary64 (double): sign, exponent and fraction bit... |
| `polynomial_calc` | 3 ($0.003) | Works with polynomials from coefficient lists (highest power first): evaluates at points (Horner), adds, subtracts, multiplies, divides w... |
| `numeric_calculus` | 5 ($0.005) | Evaluates a formula you type (x, y, t, pi, e, sin, cos, exp, ln, sqrt, ^): definite integral by adaptive Simpson with error estimate, der... |
| `interpolate_calc` | 3 ($0.003) | Estimates values between known (x, y) data points with linear, natural cubic spline, shape-preserving PCHIP (no overshoot), Lagrange poly... |
| `fft_spectrum` | 5 ($0.005) | Runs a radix-2 FFT on up to 4,096 samples (zero-padded to a power of two) with optional Hann, Hamming or Blackman window, and returns the... |
| `peak_detect` | 3 ($0.003) | Finds local maxima (and optionally minima) in a numeric series with topographic prominence, width at half prominence, optional minimum he... |
| `truth_table_minimize` | 4 ($0.004) | Parses a boolean expression (AND, OR, NOT, XOR, ->, <->; symbols & / ! ^ or words) with up to 8 variables and returns the truth table, mi... |
| `cellular_automaton_sim` | 3 ($0.003) | Simulates a 1-D elementary cellular automaton (any Wolfram rule 0-255, width up to 200, 200 steps, single-cell, seeded random or custom s... |
| `permutation_rank` | 3 ($0.003) | Works with permutations of up to 20 items: the n-th permutation in lexicographic order, the rank of a given arrangement, the next and pre... |
| `molar_mass_calc` | 2 ($0.002) | Parses a chemical formula with parentheses, brackets and hydrates (Ca(OH)2, Al2(SO4)3, CuSO4·5H2O) and returns molar mass in g/mol, atom ... |
| `periodic_element_lookup` | 1 ($0.001) | Looks up any of the 118 elements by symbol, name or atomic number, or lists a group, period or block, returning atomic number, standard a... |
| `chem_equation_balance` | 4 ($0.004) | Balances a chemical equation written like 'Fe + O2 -> Fe2O3' (parentheses and hydrates supported) by solving the atom-conservation system... |
| `solution_chem_calc` | 3 ($0.003) | Solves common lab calculations: molarity from mass, molar mass and volume; dilution (C1V1 = C2V2, any unknown); pH or pOH from concentrat... |
| `projectile_motion_calc` | 2 ($0.002) | Computes ballistic flight without air drag from launch speed, angle and launch height on Earth, Moon, Mars or a custom gravity: time of f... |
| `oscillator_calc` | 2 ($0.002) | Computes natural frequency, period and angular frequency for a spring-mass system, a simple pendulum including the exact large-amplitude ... |
| `orbit_kepler_calc` | 3 ($0.003) | Computes circular and elliptical orbit properties around Earth, Moon, Mars, Venus, Jupiter, Mercury, the Sun or a custom body: orbital pe... |
| `beam_deflection_calc` | 4 ($0.004) | Calculates maximum deflection, slope, reactions, maximum bending moment and bending stress for simply supported or cantilever beams under... |
| `gear_belt_calc` | 3 ($0.003) | Calculates the overall ratio, output speed and torque for a gear or pulley train (teeth or diameters per stage, with efficiency), the pit... |
| `bolt_torque_calc` | 2 ($0.002) | Calculates the tightening torque for a metric bolt from size, property class and lubrication (nut factor K), using the standard T = K x D... |
| `pipe_flow_calc` | 4 ($0.004) | Computes fluid flow in a full pipe: velocity, Reynolds number, flow regime, Darcy friction factor (exact Colebrook iteration), major head... |
| `heat_transfer_calc` | 4 ($0.004) | Calculates heat loss through a multi-layer wall or roof from layer materials (or conductivities) and thicknesses with optional surface fi... |
| `acoustics_calc` | 2 ($0.002) | Adds or subtracts sound levels in decibels, converts sound pressure and intensity to dB SPL, predicts level at a distance (point or line ... |
| `solar_pv_sizing_calc` | 3 ($0.003) | Sizes a solar system from daily energy use, local peak sun hours and system losses: array kW, number of panels, battery bank capacity for... |
| `psychrometrics_calc` | 2 ($0.002) | From air temperature and relative humidity computes dew point (Magnus), wet-bulb (Stull), vapor pressure, absolute humidity, humidity rat... |
| `music_theory_calc` | 3 ($0.003) | Builds correctly spelled scales and modes (major, minor, modes, pentatonic, blues), chords (triads, sevenths, ninths, sus, add9), the sev... |
| `audio_timing_calc` | 2 ($0.002) | From a tempo gives the length in milliseconds and Hz of every note value from whole to 64th (straight, dotted and triplet) for delay and ... |
| `tdee_macro_calc` | 2 ($0.002) | Estimates basal metabolic rate (Mifflin-St Jeor, Harris-Benedict, and Katch-McArdle with body fat), daily energy expenditure by activity ... |
| `body_fat_calc` | 2 ($0.002) | Estimates body fat from tape measurements (US Navy circumference method using neck, waist, hip and height) and from BMI, age and sex (Deu... |
| `due_date_calc` | 2 ($0.002) | Calculates the estimated due date (Naegele's rule with cycle-length adjustment, or 266 days from conception, or IVF embryo transfer plus ... |
| `ranked_vote_tally` | 5 ($0.005) | Counts ranked ballots (up to 2,000 ballot groups and 12 candidates) with several methods side by side: instant-runoff rounds with elimina... |
| `elo_rating_calc` | 2 ($0.002) | Computes Elo expected scores and rating updates for a game (win, draw or loss, with K-factor and optional margin-of-victory scaling), win... |
| `colorblind_simulate` | 3 ($0.003) | Simulates how up to 20 hex colours look to people with protanopia, deuteranopia, tritanopia or total colour blindness (Machado 2009 model... |
| `responsive_image_srcset_calc` | 2 ($0.002) | Builds a ready-to-paste img srcset and sizes attribute from the original pixel width, the CSS layout width at each breakpoint and the dev... |
| `geodesic_polygon_area` | 3 ($0.003) | Computes the area of a polygon given as latitude/longitude vertices on a sphere (spherical excess, the method behind GIS area tools) in s... |
| `map_tile_calc` | 2 ($0.002) | Converts between latitude/longitude and slippy-map tile numbers (z/x/y, Web Mercator as used by OSM, Google and Mapbox), returns the tile... |
| `lottery_odds_calc` | 2 ($0.002) | Calculates exact odds for pick-k-of-n lotteries with an optional bonus ball pool (Powerball and Mega Millions presets or your own game): ... |
| `maze_generate` | 3 ($0.003) | Generates a perfect maze (exactly one path between any two cells) from a seed with recursive backtracker (long winding corridors), Prim's... |
| `braille_convert` | 1 ($0.001) | Converts English text to uncontracted (grade 1) Unicode braille with capital and number indicators, punctuation, and back from braille ch... |
| `measurement_uncertainty_calc` | 4 ($0.004) | Propagates standard uncertainties through any formula of your measured values (first-order GUM method with exact partial derivatives by c... |
| `stair_slope_calc` | 2 ($0.002) | Designs a staircase from total rise (risers, riser height, tread depth, 2R+T comfort check against the common 7.75 in / 10 in residential... |
| `puzzle_generate` | 3 ($0.003) | Generates printable puzzles reproducibly: a word search grid (words hidden horizontally, vertically and diagonally, optionally backwards)... |
| `complex_number_calc` | 2 ($0.002) | Works with complex numbers written as 3+4i, -2i, 5 or {re, im}. Operations: add, subtract, multiply, divide, power (integer or complex ex... |
| `vector_calc` | 2 ($0.002) | Vector algebra for 2 to 20 dimensions (cross and triple product are 3-D): dot product, cross product, magnitude, unit vector, angle betwe... |
| `quaternion_calc` | 3 ($0.003) | Converts between unit quaternions (w, x, y, z), Euler angles (roll, pitch, yaw in degrees, aerospace Z-Y-X convention), axis-angle and 3x... |
| `root_finder` | 3 ($0.003) | Finds solutions of f(x) = 0 (or f(x) = target) for a formula you type using x, pi, e, sin, cos, tan, exp, ln, log, sqrt, abs and ^. Metho... |
| `minimize_function` | 4 ($0.004) | Finds a local minimum (or maximum) of a formula you type in x (or x, y, z). One variable uses golden-section search on [lo, hi]; two or t... |
| `markov_chain_calc` | 4 ($0.004) | Takes a row-stochastic transition matrix (up to 20 states) and returns: the stationary distribution, the distribution after n steps from... |
| `kaplan_meier_calc` | 4 ($0.004) | Estimates a survival (or time-to-event / churn) curve from durations and event flags (1 = event happened, 0 = censored): at-risk counts,... |
| `power_analysis_calc` | 3 ($0.003) | Plans a study: sample size per group for a target power, or the power for a given sample size, for a one-sample or paired t-test, a two-s... |
| `proportion_ci_calc` | 3 ($0.003) | Gives confidence intervals for x successes out of n trials with five methods (Wald, Wilson score, Agresti-Coull, Clopper-Pearson exact, J... |
| `meta_analysis_calc` | 4 ($0.004) | Pools effect sizes from several studies (mean differences, log odds ratios, log risk ratios, correlations on Fisher-z, anything with a st... |
| `information_theory_calc` | 3 ($0.003) | From probability distributions (or raw counts) computes Shannon entropy, cross-entropy, KL divergence, Jensen-Shannon divergence and dist... |
| `distance_metrics_calc` | 3 ($0.003) | Computes a panel of distances between two numeric vectors (Euclidean, squared, Manhattan, Chebyshev, Minkowski with any p, Canberra, Bray... |
| `sequence_series_calc` | 2 ($0.002) | Detects whether a list of numbers is arithmetic, geometric, quadratic or Fibonacci-like and predicts the next terms; or generates terms a... |
| `epidemic_sir_sim` | 3 ($0.003) | Simulates the classic SIR compartment model with RK4 for a population, transmission rate beta and recovery rate gamma (or R0 and infectio... |
| `population_growth_calc` | 2 ($0.002) | Models growth of a population, user base or colony: exponential growth from a rate (value after t, doubling time, growth rate from two ob... |
| `predator_prey_sim` | 3 ($0.003) | Integrates the Lotka-Volterra equations with RK4: prey growth alpha, predation beta, predator death gamma and conversion delta. Returns t... |
| `logistic_regression_fit` | 5 ($0.005) | Fits a binary logistic regression by Newton-Raphson (IRLS) on up to 500 rows and 8 predictors: intercept and coefficients with standard e... |
| `timeseries_decompose` | 4 ($0.004) | Splits a series (up to 600 values) into trend (centered moving average over one season), seasonal indices for each position in the cycle,... |
| `autocorrelation_calc` | 3 ($0.003) | Computes the autocorrelation and partial autocorrelation functions up to a chosen lag with approximate 95% significance bounds, flags sig... |
| `inequality_index_calc` | 3 ($0.003) | From incomes, sales, wealth or any non-negative amounts (optionally weighted by group size) computes the Gini coefficient, Lorenz curve p... |
| `convex_hull_calc` | 3 ($0.003) | Computes the convex hull of up to 500 2-D points (Andrew monotone chain) with its area, perimeter and extreme points; tests whether query... |
| `rocket_equation_calc` | 3 ($0.003) | Solves the Tsiolkovsky rocket equation for any one unknown: delta-v from specific impulse and mass ratio, the propellant needed for a del... |
| `relativity_calc` | 3 ($0.003) | From a speed (as a fraction of c, in m/s or km/s) returns the Lorentz factor, time dilation and length contraction for a given proper tim... |
| `photon_wave_calc` | 3 ($0.003) | Converts between wavelength, frequency, wavenumber and photon energy (joules and eV) in vacuum or a medium with refractive index, names t... |
| `radioactive_decay_calc` | 2 ($0.002) | Computes exponential decay for isotopes or any first-order process: remaining quantity after a time, time to reach a fraction, decay cons... |
| `doppler_calc` | 2 ($0.002) | Classical Doppler effect for sound with moving source and observer (any speeds and the speed of sound), radar/lidar speed from a frequenc... |
| `optics_calc` | 3 ($0.003) | Solves the thin-lens / spherical-mirror equation for image distance, focal length or object distance with magnification, image type (real... |
| `gas_laws_calc` | 3 ($0.003) | Solves ideal gas (any one of P, V, n, T), the combined gas law for a missing state variable, Dalton's partial pressures from moles, Graha... |
| `thermo_cycle_calc` | 3 ($0.003) | Computes the ideal efficiency of a Carnot engine from reservoir temperatures, Otto (compression ratio), Diesel (compression and cutoff ra... |
| `kinematics_solver` | 2 ($0.002) | Solves the SUVAT equations for straight-line motion with constant acceleration. Provide any three of displacement s, initial velocity u,... |
| `incline_friction_calc` | 3 ($0.003) | For a block on a ramp: normal force, force along the slope, maximum static friction, whether it slides, the acceleration down (with kinet... |
| `empirical_formula_calc` | 3 ($0.003) | Finds the empirical formula from the percent (or gram) composition of up to 8 elements by converting to moles and scaling to small whole... |
| `stoichiometry_calc` | 3 ($0.003) | From a balanced equation (coefficients and molar masses) and the grams (or moles) of each reactant, finds the limiting reagent, the theor... |
| `reaction_kinetics_calc` | 3 ($0.003) | Zero-, first- and second-order integrated rate laws (concentration after t, time to reach a concentration, half-life), identification of... |
| `titration_curve_calc` | 3 ($0.003) | Computes the pH curve for titrating a monoprotic strong acid or weak acid (from pKa) with a strong base, solving the exact charge balance... |
| `thermal_expansion_calc` | 2 ($0.002) | Computes linear expansion (change in length and final length) for common materials or a custom coefficient, the expansion gap or joint mo... |
| `column_buckling_calc` | 4 ($0.004) | Computes the critical buckling load of a column from its material, section (rectangle, solid or hollow round, or custom I and A), length... |
| `pressure_vessel_calc` | 3 ($0.003) | Hoop and longitudinal stress of a thin-walled cylinder or sphere under internal pressure, the wall thickness required for an allowable st... |
| `mohr_circle_calc` | 3 ($0.003) | From normal stresses sigma-x, sigma-y and shear tau-xy returns the principal stresses and their orientation, the maximum in-plane shear s... |
| `gravitation_calc` | 2 ($0.002) | Uses built-in mass and radius of the Sun, eight planets, the Moon and Pluto (or custom values) to give surface gravity, escape velocity,... |
| `stress_strain_calc` | 3 ($0.003) | Given any two elastic constants among Young's modulus E, shear modulus G, bulk modulus K, Poisson's ratio and Lame's lambda, returns all... |
| `fluid_statics_calc` | 3 ($0.003) | Pressure at a depth for any liquid density (gauge and absolute), buoyant force and whether an object floats with the fraction submerged,... |
| `heat_mixing_calc` | 3 ($0.003) | Finds the equilibrium temperature of up to 6 masses mixed or placed in contact (water, ice, steam, metals, glass, oil and other materials... |
| `bayesian_update_calc` | 4 ($0.004) | Updates a Beta prior with successes and failures (A/B tests, conversion rates, defect rates) to a posterior with mean, mode, credible int... |
| `collision_probability_calc` | 2 ($0.002) | Probability of at least one collision when n items fall into d buckets (birthdays, hash values, random IDs, UUIDs), the number of items f... |
| `random_walk_calc` | 3 ($0.003) | For a gambler with a starting stake, a target and a win probability per bet, returns the probability of ruin and of reaching the target a... |
| `optimal_stopping_calc` | 3 ($0.003) | Solves the classic secretary problem (hire the best of n candidates seen one at a time, no going back): the optimal number to skip, the s... |
| `numeral_systems_calc` | 2 ($0.002) | Converts a non-negative or negative integer (up to 40 digits) to and from balanced ternary, base -2 (negabinary), factoradic, Zeckendorf... |
| `significant_figures_calc` | 2 ($0.002) | Counts the significant figures in a number written as text (leading, trailing and captive zeros, scientific notation, trailing decimal po... |
| `taylor_series_calc` | 3 ($0.003) | Expands common functions (e^x, sin, cos, ln(1+x), arctan, sinh, cosh, 1/(1-x), sqrt(1+x), (1+x)^alpha) around 0 to a chosen order, evalua... |
| `ac_impedance_calc` | 3 ($0.003) | Computes reactance and impedance of a resistor, inductor and capacitor in series or in parallel at a frequency: magnitude and phase angle... |
| `resistor_network_calc` | 3 ($0.003) | Computes the equivalent of resistors in series or parallel (with power split and current share for a voltage), finds the nearest standard... |
| `three_phase_power_calc` | 3 ($0.003) | Solves three-phase AC power from line voltage and any of current, real power or apparent power with the power factor: kW, kVA, kVAR, line... |
| `transformer_calc` | 3 ($0.003) | From primary and secondary voltage (or turns) and a kVA rating gives the turns ratio, rated primary and secondary current (single or thre... |
| `motor_torque_speed_calc` | 3 ($0.003) | Converts between horsepower, kW and torque at a speed (power = torque x speed), gives the synchronous speed of an AC induction motor from... |
| `battery_pack_calc` | 3 ($0.003) | Designs a pack from cells (Li-ion, LiFePO4, lead-acid, NiMH or custom voltage): pack voltage, capacity, energy in Wh and kWh and maximum... |
| `lighting_calc` | 3 ($0.003) | Applies the lumen method: from room area and a target illuminance (presets for homes, offices, workshops, retail and more) with the coeff... |
| `rc_transient_calc` | 3 ($0.003) | Calculates the charging or discharging of an RC circuit (capacitor voltage and current) or the rise and decay of an RL circuit (inductor... |
| `opamp_gain_calc` | 3 ($0.003) | Gain, output voltage and closed-loop bandwidth for standard operational amplifier stages: inverting, non-inverting, summing (up to 6 inpu... |
| `electrical_load_calc` | 3 ($0.003) | Adds up appliances (watts or amps, quantity, hours per day) on a circuit or panel: total watts, amps, the 125% continuous load, the next... |
| `generator_sizing_calc` | 3 ($0.003) | Adds the running watts of everything that runs at once, finds the largest extra starting (surge) demand of motor loads (or estimates it a... |
| `hvac_load_calc` | 3 ($0.003) | Rule-of-thumb sizing of a room's cooling (or heating) capacity: area times a climate factor, adjusted for ceiling height, insulation qual... |
| `duct_sizing_calc` | 3 ($0.003) | Sizes HVAC ducts with the equal-friction method: round duct diameter and air velocity for a CFM and design friction rate (default 0.08 in... |
| `drywall_calc` | 2 ($0.002) | Estimates drywall for one or more rooms from lengths, widths and ceiling height (walls and optionally ceilings), subtracts door and windo... |
| `tile_calc` | 2 ($0.002) | Counts the tiles for a rectangular area from tile size, joint width, waste for the layout pattern (straight, diagonal, herringbone), roun... |
| `fence_calc` | 2 ($0.002) | Estimates a wood fence from length, height, post spacing, picket width and gap, rails per section and gates: line posts and corner or gat... |
| `deck_calc` | 3 ($0.003) | Estimates a rectangular deck from its size: decking boards (including gap and waste), joists at 12, 16 or 24 inch spacing, the number of... |
| `gravel_mulch_calc` | 2 ($0.002) | Converts an area (or length and width, or a circle) and a depth into cubic yards, cubic metres and cubic feet with a compaction allowance... |
| `tank_volume_calc` | 3 ($0.003) | Computes the capacity in US gallons, litres and cubic metres of a rectangular tank or pool, a round (vertical cylinder) tank or pool, an... |
| `wallpaper_calc` | 2 ($0.002) | Calculates how many rolls of wallpaper a room needs from wall perimeter or room size, wall height, roll width and length, pattern repeat... |
| `roof_rafter_calc` | 3 ($0.003) | From the building span (or half-span run), the roof pitch as rise per 12 inches (or angle) and the overhang, calculates the common rafter... |
| `ladder_safety_calc` | 2 ($0.002) | Applies the 4-to-1 ladder rule: the base distance for a given wall contact height, the ladder length required to reach a height with the... |
| `one_rep_max_calc` | 2 ($0.002) | Estimates a one-repetition maximum from a submaximal set using the Epley, Brzycki, Lander, Lombardi, Mayhew, O'Connor, Wathan and McGloth... |
| `vo2max_calc` | 3 ($0.003) | Estimates VO2 max in ml/kg/min from a Cooper 12-minute run distance, a 1.5-mile run time, the Rockport 1-mile walk, the heart-rate ratio... |
| `calorie_burn_calc` | 2 ($0.002) | Estimates energy expenditure as MET x weight (kg) x hours for 40 common activities from the 2011 Compendium of Physical Activities, with... |
| `hydration_calc` | 2 ($0.002) | Estimates daily fluid needs from body weight, exercise duration and intensity, hot climate and altitude, using 30-35 ml per kg plus exerc... |
| `sleep_cycle_calc` | 2 ($0.002) | Computes bedtimes that line up with 90-minute sleep cycles for a wake-up time (or wake-up times for a bedtime), with the fall-asleep late... |
| `ideal_weight_calc` | 2 ($0.002) | Computes ideal body weight from height and sex with five classic formulas (Devine, Robinson, Miller, Hamwi, B.J. Devine) plus the healthy... |
| `body_ratios_calc` | 3 ($0.003) | Computes anthropometric ratios from height, weight, waist, hip, neck: waist-to-hip ratio, waist-to-height ratio, A Body Shape Index (ABSI... |
| `cycling_power_calc` | 3 ($0.003) | Solves the standard cycling power equation (gravity, rolling resistance, aerodynamic drag, drivetrain loss) for the power needed at a spe... |
| `bakers_percent_calc` | 3 ($0.003) | Converts between baker's percentages and weights: from flour weight and percentages gives each ingredient's grams, or scales a recipe to... |
| `brew_abv_calc` | 3 ($0.003) | Computes alcohol by volume from original and final gravity (standard and the Hall 'advanced' formula), apparent attenuation, calories per... |
| `coffee_brew_calc` | 2 ($0.002) | Gives the coffee dose and water amount for a method (pour over, French press, espresso, AeroPress, cold brew, moka) at a chosen brew rati... |
| `pizza_dough_calc` | 2 ($0.002) | Calculates dough ingredients for a number of pizzas of a given size and style (Neapolitan, New York, Detroit, pan, Roman) with hydration,... |
| `roast_time_calc` | 2 ($0.002) | Gives oven temperature, minutes per pound or kilo, the total roast time, target internal temperature (USDA safe or preferred doneness), t... |
| `brine_calc` | 2 ($0.002) | Computes the salt (and sugar) for a wet brine at a target salt percent by weight (or the percent from a given recipe), the suggested brin... |
| `plant_spacing_calc` | 2 ($0.002) | Calculates how many plants fit a bed or row from the spacing for 30 vegetables, herbs and flowers (in-row and between-row), the rows and... |
| `lawn_fertilizer_calc` | 2 ($0.002) | Computes how much fertilizer to spread for a target nitrogen rate (default 1 lb N per 1000 ft2) from the product's N-P-K percentages, the... |
| `soil_mix_calc` | 2 ($0.002) | Computes the volume of a raised bed, round pot or container and splits it into soil components using a recipe (Mel's Mix 1/3 each, pottin... |
| `irrigation_calc` | 3 ($0.003) | Computes sprinkler precipitation rate (inches per hour) from flow and area or head spacing, the run time to deliver a target depth (defau... |
| `tire_size_calc` | 3 ($0.003) | Decodes a metric tire size such as 225/45R17 into width, sidewall, rim, overall diameter, circumference and revolutions per mile, and com... |
| `bicycle_gearing_calc` | 3 ($0.003) | Computes gear inches, metres of development and speed at a cadence for each chainring and cassette sprocket combination for a bike with a... |
| `ev_charge_time_calc` | 3 ($0.003) | Estimates the time to charge an electric vehicle between two states of charge for AC level 1, level 2 or DC fast charging, applying onboa... |
| `towing_payload_calc` | 3 ($0.003) | Checks a trailer setup against vehicle ratings: tongue weight (as percent of the trailer weight), payload used by passengers, cargo and t... |
| `engine_displacement_calc` | 3 ($0.003) | Calculates displacement in cc, litres and cubic inches from bore, stroke and cylinders, the bore-to-stroke ratio, the mean piston speed a... |
| `braking_distance_calc` | 3 ($0.003) | Computes stopping distance as reaction distance plus braking distance (v squared over 2 mu g, grade adjusted) from speed, reaction time a... |
| `paper_size_calc` | 2 ($0.002) | Looks up ISO 216 A0-A10, B0-B10, C0-C10 and North American sizes (Letter, Legal, Tabloid, Ledger, Executive, ANSI A-E, Arch A-E), returns... |
| `bike_fit_calc` | 3 ($0.003) | Gives road and mountain frame size from inseam and height, saddle height by the LeMond (0.883), Hamley (1.09) and Competitive (0.885) met... |
| `solar_panel_tilt_calc` | 3 ($0.003) | Recommends fixed tilt angles by latitude (year-round, summer, winter, spring/autumn), the azimuth direction by hemisphere, the tilt-loss... |
| `wind_turbine_power_calc` | 3 ($0.003) | Computes the swept area, available wind power, the power at a wind speed using a power coefficient with cut-in, rated and cut-out speeds,... |
| `lease_liability_calc` | 4 ($0.004) | Computes the present value of lease payments at the incremental borrowing rate (payments in advance or arrears, optional escalation), the... |
| `dscr_coverage_calc` | 3 ($0.003) | Computes the debt service coverage ratio (NOI or EBITDA over principal plus interest), interest coverage, fixed-charge coverage, net debt... |
| `property_tax_proration_calc` | 3 ($0.003) | Prorates an annual or periodic charge (property tax, HOA dues, rent, utilities) between seller and buyer for a closing date on a 365-day,... |
| `biweekly_mortgage_calc` | 3 ($0.003) | Compares a standard monthly payment loan with a biweekly plan (half the monthly payment every two weeks, which makes 26 half-payments or... |
| `technical_indicators_calc` | 4 ($0.004) | Computes standard indicators from supplied prices (and optional highs and lows): simple and exponential moving averages, Wilder RSI, MACD... |
| `pivot_points_calc` | 3 ($0.003) | Computes support and resistance levels from the previous period's high, low and close using the classic, Fibonacci, Woodie and Camarilla... |
| `self_employment_tax_calc` | 4 ($0.004) | Computes US self-employment tax for a sole proprietor or partner: 92.35 percent of net profit, 12.4 percent Social Security up to the wag... |
| `expense_split_settle_calc` | 3 ($0.003) | Given the people in a group, what each paid and each person's share (equal, by weights or exact amounts), computes every net balance and... |
| `cost_basis_lots_calc` | 4 ($0.004) | Matches a sale against purchase lots using FIFO, LIFO, HIFO (highest cost first), lowest cost, or average cost, giving the cost basis, pr... |
| `revenue_recognition_schedule` | 4 ($0.004) | Builds a monthly revenue recognition schedule for a contract amount: ratable over the term (daily or monthly convention), by percent comp... |
| `apr_calc` | 4 ($0.004) | Finds the annual percentage rate that equates the amount financed (loan minus upfront fees) with the payment stream, the finance charge,... |
| `rent_vs_buy_calc` | 4 ($0.004) | Compares buying a home with renting over a horizon: mortgage, property tax, insurance, maintenance, closing and selling costs, appreciati... |
| `position_sizing_calc` | 3 ($0.003) | Computes the position size so that a stop-out loses a chosen percent of the account, the dollar risk, position value and leverage, risk-r... |
| `eoq_calc` | 3 ($0.003) | Computes the economic order quantity from annual demand, ordering cost and holding cost (per unit or as a percent of price), orders per y... |
| `newsvendor_calc` | 3 ($0.003) | Computes the single-period optimal stock level from underage and overage cost (critical ratio) with normally distributed demand, the expe... |
| `oee_takt_calc` | 3 ($0.003) | Computes Overall Equipment Effectiveness from planned time, downtime, ideal cycle time, total and good count, with the six-big-loss split... |
| `six_sigma_calc` | 3 ($0.003) | Converts between defects, opportunities, DPMO, process yield and sigma level (with the conventional 1.5-sigma shift or without), computes... |
| `process_capability_calc` | 4 ($0.004) | Computes capability indices from raw measurements or a mean and standard deviation against lower and upper specification limits: Cp, Cpk,... |
| `control_chart_calc` | 4 ($0.004) | Calculates centre lines and 3-sigma control limits for variables charts (X-bar and R, X-bar and S, individuals and moving range) and attr... |
| `fmea_calc` | 3 ($0.003) | Scores failure modes with severity, occurrence and detection (1-10), computes the Risk Priority Number, an action-priority class (High /... |
| `seasonality_index_calc` | 3 ($0.003) | Computes classical multiplicative seasonal indexes from a series with a known period (12 months, 4 quarters, 7 days) using ratio-to-movin... |
| `price_elasticity_calc` | 3 ($0.003) | Computes price elasticity of demand from two price-quantity observations (arc/midpoint and point methods), classifies it as elastic or in... |
| `funnel_conversion_calc` | 3 ($0.003) | Takes the counts at each funnel stage and returns step and overall conversion, drop-off counts, the weakest step, the top-of-funnel volum... |
| `bandit_sim_calc` | 3 ($0.003) | Given the successes and trials of each arm (variant), computes the posterior mean and 95 percent credible interval, the probability each... |
| `priority_scoring_calc` | 2 ($0.002) | Scores and ranks a list of ideas or backlog items with RICE (reach x impact x confidence / effort), ICE (impact x confidence x ease), WSJ... |
| `okr_score_calc` | 2 ($0.002) | Scores key results from start, current and target values (increase or decrease), caps progress between 0 and 1 (optionally allowing stret... |
| `gage_rr_calc` | 4 ($0.004) | Measurement system analysis from a crossed study (operators x parts x repeated trials) using the average-and-range method: equipment vari... |
| `acceptance_sampling_calc` | 3 ($0.003) | Evaluates a single-sampling plan (sample size n, accept number c) with the exact binomial or hypergeometric distribution: the probability... |
| `learning_curve_calc` | 3 ($0.003) | Applies the learning curve T(n) = T1 x n^b with b = log2(rate): predicts the time or cost of the n-th unit, the cumulative total and aver... |
| `freelance_rate_calc` | 3 ($0.003) | Works backwards from the take-home income you want to the hourly and day rate: adds business costs, self-employment and income tax set-as... |
| `meeting_cost_calc` | 2 ($0.002) | Estimates the cost of a meeting from attendees' salaries or hourly rates (with overhead load), the duration, how often it recurs, the ann... |
| `kanban_flow_metrics_calc` | 3 ($0.003) | From completed-item start and end dates computes cycle time (average, median, 85th and 95th percentile), weekly throughput, average work... |
| `wash_sale_check_calc` | 3 ($0.003) | Scans a list of buys and sells of one security (or substantially identical ones) and flags each loss sale that has a purchase within 30 d... |
| `arm_mortgage_calc` | 4 ($0.004) | Builds an ARM payment path from the initial fixed period, adjustment frequency, index forecast, margin and the initial, periodic and life... |
| `student_loan_repayment_calc` | 4 ($0.004) | Compares repayment plans for a loan balance: the standard 10-year, an extended 25-year, a graduated plan (payments step up every two year... |
| `mortgage_points_breakeven_calc` | 3 ($0.003) | Compares mortgage offers that trade upfront discount points for a lower rate: monthly payment, cost of points, monthly savings, break-eve... |
| `bond_ladder_calc` | 3 ($0.003) | Builds an evenly spaced bond or CD ladder: the amount per rung, maturity schedule, annual coupon income, the weighted average yield and m... |
| `rebalance_calc` | 3 ($0.003) | Computes the buy and sell amounts (and units, when prices are given) that bring a portfolio back to target weights, optionally using a ne... |
| `dca_drip_calc` | 3 ($0.003) | Simulates regular contributions into a price series you provide: units bought each period, average cost per unit, total invested, current... |
| `min_variance_portfolio_calc` | 4 ($0.004) | Finds the long-only or unconstrained minimum-variance weights and the maximum-Sharpe (tangency) portfolio for up to six assets given expe... |
| `fire_number_calc` | 3 ($0.003) | Computes the financial-independence target from annual expenses and a safe withdrawal rate, years to reach it from current savings, annua... |
| `yield_comparison_calc` | 2 ($0.002) | Compares a taxable and a tax-exempt (municipal) yield: tax-equivalent yield, after-tax yield for both, the break-even marginal tax rate,... |
| `ahp_calc` | 3 ($0.003) | Takes a square pairwise-comparison matrix on Saaty's 1 to 9 scale (reciprocals filled in automatically from the upper triangle), and retu... |
| `decision_analysis_calc` | 3 ($0.003) | Evaluates a payoff table (actions by states of nature): expected monetary value with optional probabilities, expected value of perfect in... |
| `price_sensitivity_meter_calc` | 3 ($0.003) | Computes the Van Westendorp curves from respondents' too-cheap, cheap, expensive and too-expensive prices, and returns the four intersect... |
| `tolerance_stackup_calc` | 3 ($0.003) | Analyses a one-dimensional tolerance chain: each part has a nominal, plus/minus tolerance and direction (adds or subtracts to the gap). R... |
| `cusum_ewma_calc` | 3 ($0.003) | Runs tabular CUSUM (upper and lower, with reference value k and decision interval h in sigma units) and an EWMA chart with exact control... |
| `weibull_fit_calc` | 3 ($0.003) | Fits a two-parameter Weibull to failure (and optionally censored) times by median-rank regression and by maximum likelihood, returning th... |
| `schedule_risk_sim_calc` | 4 ($0.004) | Simulates the finish time of a task dependency network with triangular (min, most likely, max) durations using a seeded generator, return... |
| `market_size_tam_calc` | 2 ($0.002) | Builds total, serviceable and obtainable market estimates two ways: top-down from a population or total spend narrowed by percentage filt... |
| `n_queens_solve` | 2 ($0.002) | Counts the solutions of the N-queens puzzle (n up to 12) with a bitmask backtracker, returns the first few as column lists and ASCII boar... |
| `hanoi_solve` | 2 ($0.002) | Solves the Tower of Hanoi for up to 30 disks: the minimum number of moves (2^n - 1), the move list for up to 12 disks, the position of ev... |
| `nim_solve` | 2 ($0.002) | Solves Nim for up to 20 piles: the nim-sum (XOR), whether the player to move wins, a winning move, in normal or misere play. With a set o... |
| `tictactoe_solve` | 2 ($0.002) | Solves any legal tic-tac-toe position by full minimax: the game result with perfect play, every legal move with its outcome (win, draw, l... |
| `chess_fen_calc` | 2 ($0.002) | Parses and validates a chess position in Forsyth-Edwards Notation: six fields, eight ranks of eight squares, exactly one king per side, n... |
| `crossword_numbering_calc` | 2 ($0.002) | Numbers a crossword grid the standard way from rows of text where # marks a block: every cell that starts an across or down entry of two... |
| `scrabble_score_calc` | 2 ($0.002) | Scores words with standard Scrabble (or Words With Friends) letter values. Give premium squares per letter as 'l2', 'l3' (letter multipli... |
| `sliding_puzzle_solve` | 3 ($0.003) | Checks whether a sliding-tile arrangement (2x2 up to 4x4) is solvable using inversion parity, and for small puzzles finds a short move se... |
| `nash_equilibrium_calc` | 3 ($0.003) | Analyses a two-player normal-form game given the row and column payoff matrices (up to 6x6): every pure-strategy Nash equilibrium, iterat... |
| `fractal_ascii_calc` | 3 ($0.003) | Renders the Mandelbrot set, a Julia set (given the constant c) or the Burning Ship fractal as text art using escape-time iteration, with... |
| `golf_handicap_calc` | 3 ($0.003) | Computes WHS score differentials ((113 / slope) x (adjusted gross score - course rating - playing conditions adjustment)) for up to 20 re... |
| `bowling_score_calc` | 2 ($0.002) | Scores a ten-pin bowling game from the list of pins knocked down per roll: frame-by-frame running totals with strike and spare bonuses, t... |
| `baseball_stats_calc` | 3 ($0.003) | Computes batting average, on-base percentage, slugging, OPS, ISO and BABIP from a batting line; ERA, WHIP, strikeouts and walks per nine,... |
| `cricket_stats_calc` | 3 ($0.003) | Computes batting average and strike rate (runs, dismissals, balls), bowling average, economy and strike rate (runs, wickets, balls), the... |
| `tennis_win_prob_calc` | 3 ($0.003) | Given each player's probability of winning a point on their own serve, computes the chance of holding serve, winning a tiebreak, winning... |
| `special_numbers_calc` | 2 ($0.002) | Tests an integer for the classic special-number families: perfect, abundant or deficient (with divisor sum), amicable partner, happy, nar... |
| `pythagorean_triples_calc` | 2 ($0.002) | Generates Pythagorean triples with Euclid's formula (primitive triples first, optionally with their multiples) up to a hypotenuse limit,... |
| `gray_code_calc` | 2 ($0.002) | Converts integers between binary and reflected Gray code, lists the Gray code sequence for up to 6 bits (each step differs in one bit), a... |
| `hamming_code_codec` | 2 ($0.002) | Encodes 4-bit data nibbles into Hamming(7,4) codewords (or extended Hamming(8,4) with an overall parity bit for double-error detection),... |
| `rle_codec` | 2 ($0.002) | Run-length encodes text into runs and a compact count-then-character string (for text without digits), decodes a compact string or run li... |
| `phonetic_code_calc` | 2 ($0.002) | Computes American Soundex (letter plus three digits, with the H/W rule), Refined Soundex and a simple Metaphone-style key for names, and... |
| `twos_complement_calc` | 2 ($0.002) | Converts integers to and from two's complement, one's complement and sign-magnitude binary and hex at a chosen bit width (up to 64), show... |
| `feature_scaling_calc` | 3 ($0.003) | Rescales one or more numeric columns for machine learning or charting: min-max to a target range, z-score standardisation (sample or popu... |
| `train_test_split_calc` | 3 ($0.003) | Produces reproducible row-index splits for machine learning: a train/validation/test split by fraction, stratified by class labels when s... |
| `social_security_claiming_calc` | 4 ($0.004) | From your full-retirement-age benefit (PIA) and birth year, computes the monthly benefit if you claim at each age from 62 to 70 (early re... |
| `rmd_calc` | 3 ($0.003) | Computes the required minimum distribution for a retirement account from the prior year-end balance and age using the IRS Uniform Lifetim... |
| `net_worth_calc` | 2 ($0.002) | Totals assets and liabilities by category to give net worth, liquid net worth, the debt-to-asset ratio, liquidity coverage in months of e... |
| `emergency_fund_calc` | 2 ($0.002) | Sets an emergency fund target from essential monthly expenses and a risk profile (job stability, number of earners, dependents, income va... |
| `college_savings_calc` | 3 ($0.003) | Projects the cost of college from today's annual cost, tuition inflation and years until enrollment, totals the cost over the years of st... |
| `life_insurance_needs_calc` | 3 ($0.003) | Estimates the life insurance cover a household needs by two methods: income replacement (present value of the income you would need for a... |
| `tax_loss_harvest_calc` | 4 ($0.004) | Takes tax lots (shares, cost basis, current price, days held) and your realised gains and tax rates, classifies each lot as short- or lon... |
| `futures_basis_calc` | 3 ($0.003) | Computes the theoretical futures price from spot, financing rate, dividend or convenience yield and storage cost using cost of carry (sim... |
| `staking_yield_calc` | 3 ($0.003) | Projects crypto staking returns from principal, advertised APR, compounding frequency, validator commission, token price path and fees: n... |
| `impermanent_loss_calc` | 3 ($0.003) | Computes the impermanent loss of a 50/50 constant-product AMM position (Uniswap v2 style) when the price ratio changes: pool value versus... |
| `pension_lump_sum_calc` | 4 ($0.004) | Compares a pension's monthly annuity with a lump-sum offer: the present value of the annuity at your discount rate (with optional annual... |
| `zodiac_calc` | 2 ($0.002) | Looks up the Western (tropical) zodiac sign for a date with its element, modality, ruling planet, date range and a cusp warning when the... |
| `density_altitude_calc` | 3 ($0.003) | Computes pressure altitude from field elevation and altimeter setting, the ISA temperature and deviation, density altitude (optionally co... |
| `keyword_density_calc` | 3 ($0.003) | Counts word frequency in a text (optionally ignoring common stop words), lists the most frequent one-, two- and three-word phrases with t... |
| `mining_profit_calc` | 3 ($0.003) | Estimates proof-of-work mining economics from your hashrate, power draw, electricity price, pool fee, network difficulty (or network hash... |
| `apportionment_calc` | 3 ($0.003) | Allocates a fixed number of seats among parties or states by the main methods: Jefferson/D'Hondt, Webster/Sainte-Lague, Hamilton/largest... |
| `gamblers_ruin_calc` | 3 ($0.003) | Solves the classic gambler's ruin for a win probability p per bet: the probability of reaching a target before going broke, the probabili... |
| `darts_checkout_calc` | 2 ($0.002) | Finds the ways to finish a darts leg from a remaining score between 2 and 170 using up to three darts with a double (or the bullseye) to... |
| `spaced_repetition_calc` | 2 ($0.002) | Computes the next review dates for flashcards using the SuperMemo SM-2 algorithm from a sequence of recall grades (0 to 5): interval in d... |
| `pomodoro_schedule_calc` | 2 ($0.002) | Builds a Pomodoro timetable from a start time and the amount of focused work: blocks of work (default 25 minutes) separated by short brea... |
| `icm_calc` | 3 ($0.003) | Computes the Independent Chip Model equity of each player's chip stack for a tournament payout structure (up to 9 players and 5 paid plac... |
| `race_predictor_calc` | 3 ($0.003) | Predicts race times at other distances from a recent performance with Riegel's formula (T2 = T1 x (D2/D1)^1.06) and with the Daniels-Gilb... |
| `swim_pace_calc` | 2 ($0.002) | Calculates swim pace per 100 metres or yards from a distance and time, the Critical Swim Speed from 400 m and 200 m time trials and the t... |
| `betting_odds_calc` | 3 ($0.003) | Converts odds between American (moneyline), decimal and fractional formats and implied probability, removes the bookmaker margin from a m... |
| `caffeine_clearance_calc` | 2 ($0.002) | Models caffeine from a list of doses (mg and clock time) with first-order elimination (default half-life 5 hours): the amount still in yo... |
| `typing_speed_calc` | 2 ($0.002) | Calculates typing speed using the standard five-characters-per-word convention: gross WPM, net WPM after uncorrected errors, characters p... |
| `amendment_history_build` | 6 ($0.006) | Builds an amendment history for an agreement from the amendments you list. Enter the original title and date and up to 25 amendments (num... |
| `calibration_due_calc` | 7 ($0.007) | Calibration due-date tracker. Enter up to 200 instruments (id, optional name, last calibration date and a calibration interval in months... |
| `cam_reconciliation_calc` | 10 ($0.010) | Common area maintenance (CAM) reconciliation worksheet for one tenant. Enter up to 40 expense lines (name, amount, controllable yes or no... |
| `clause_numbering_calc` | 6 ($0.006) | Outline numbering for contracts and policies. Enter up to 100 items in document order, each with a level from 1 to 4, a heading, optional... |
| `contract_savings_calc` | 8 ($0.008) | Contract savings tracker for procurement. Enter up to 100 items with annual volume, the baseline price (for example the last price paid)... |
| `contract_value_schedule_calc` | 7 ($0.007) | Contract value schedule by contract year. Enter a start date, a term in months (up to 120), an annual fee, an optional yearly escalator p... |
| `customer_concentration_calc` | 6 ($0.006) | Customer revenue concentration. Enter up to 300 customers with revenue (repeated names are added together, ignoring case) and an optional... |
| `customer_health_score_calc` | 9 ($0.009) | Weighted customer health score. Define up to 10 health metrics with weights, then enter up to 200 customers with a 0 to 100 score for eac... |
| `defect_pareto_calc` | 7 ($0.007) | Defect Pareto analysis. Enter up to 100 defect lines (type and count; repeated types are added together, ignoring case) and optionally th... |
| `exhibit_reference_check` | 6 ($0.006) | Cross-checks exhibit, schedule, annex and appendix references in a document. Paste the text (up to 20,000 characters) and list the attach... |
| `failed_payment_recovery_calc` | 6 ($0.006) | Failed-payment recovery analysis for subscription billing. Enter up to 500 failed payments, each with the amount and the retry attempt on... |
| `inspection_lot_disposition_calc` | 7 ($0.007) | Lot disposition log for single-sampling inspection. Enter up to 100 lots (lot id, lot size, sample size, defects found in the sample and... |
| `lease_rent_schedule_calc` | 9 ($0.009) | Commercial or residential lease rent schedule. Enter a start date, a term in months (up to 120), the starting monthly rent, an annual esc... |
| `license_utilization_calc` | 7 ($0.007) | Software license utilization. Enter up to 100 products with licensed seats, active seats and an optional annual cost per license, plus an... |
| `milestone_payment_schedule_calc` | 7 ($0.007) | Milestone payment schedule for a fixed-price contract. Enter the contract value and up to 24 milestones with a name, a percent of the con... |
| `mrr_bridge_calc` | 8 ($0.008) | MRR bridge from customer-level monthly recurring revenue. Enter up to 500 customers with MRR at the start and end of the period and, for... |
| `ncr_aging_report_calc` | 8 ($0.008) | Nonconformance report (NCR) aging report. Enter up to 300 NCRs (id, opened date, optional closed date, severity of critical, major or min... |
| `numeric_sequence_gap_find` | 6 ($0.006) | Finds gaps and duplicates in a sequence of whole numbers such as invoice, check, PO or ticket numbers. Enter up to 2000 integers in any o... |
| `operating_expense_ratio_calc` | 8 ($0.008) | Operating statement ratios for a rental property. Enter gross potential rent, vacancy and credit loss, other income, up to 30 expense lin... |
| `party_block_generate` | 6 ($0.006) | Assembles the opening paragraph, notice blocks and signature blocks for an agreement from the parties you enter. Give a title, an effecti... |
| `period_change_table_calc` | 7 ($0.007) | Period-over-period change table. Enter up to 60 consecutive periods, each with a label and a value, and optionally the number of periods... |
| `prepaid_credit_drawdown_calc` | 7 ($0.007) | Prepaid credit drawdown. Enter up to 30 credit grants (id, amount, grant date, optional expiry date) and up to 200 usage events (date, am... |
| `price_waterfall_calc` | 7 ($0.007) | Price waterfall (pocket price) analysis. Enter up to 50 products with a list price, units sold, an on-invoice discount percent, an off-in... |
| `pricing_model_compare_calc` | 9 ($0.009) | Compares fixed-price, time-and-materials and capped time-and-materials pricing for one project under different overrun scenarios. Enter t... |
| `project_profitability_calc` | 9 ($0.009) | Project profitability table for agencies. Enter up to 60 projects with revenue, hours logged, optional direct costs, an optional cost per... |
| `proposal_estimate_calc` | 8 ($0.008) | Proposal price estimator from hours by role. Enter up to 12 phases, each with up to 10 role lines (role and hours), a bill rate per role,... |
| `purchase_commitment_report_calc` | 9 ($0.009) | Purchase order commitment report. Enter up to 200 purchase orders with PO number, supplier, ordered amount, received amount and invoiced... |
| `quote_options_compare_calc` | 7 ($0.007) | Side-by-side comparison of up to 6 quote options (for example Basic, Standard and Premium). Each option has up to 30 lines (description,... |
| `rate_card_builder_calc` | 10 ($0.010) | Billable rate card builder for agencies and freelancers. Enter up to 20 roles with an annual salary or target pay and a target utilizatio... |
| `relative_deadline_calc` | 7 ($0.007) | Computes dated deadlines from an anchor date. Enter an anchor date (for example a notice date) and up to 60 deadlines, each with a name,... |
| `renewal_calendar_calc` | 7 ($0.007) | Renewal and notice calendar for a portfolio of contracts. Enter up to 100 contracts (name, start date, initial term in months, auto-renew... |
| `renewal_forecast_calc` | 8 ($0.008) | Renewal pipeline forecast. Enter up to 200 upcoming renewals (account, ARR, renewal date, an optional probability percent, and an optiona... |
| `rent_roll_summary_calc` | 9 ($0.009) | Rent roll summary for a residential or commercial property. Enter up to 300 units (unit name, status of occupied, notice or vacant, optio... |
| `retainer_burn_calc` | 7 ($0.007) | Retainer hours burn tracker. Enter the retainer hours for the period, any rollover hours brought in, the period start and end dates, an a... |
| `rfq_price_score_calc` | 10 ($0.010) | RFQ bid comparison from line-item prices. List up to 30 RFQ items with quantities, then up to 20 bids, each with a unit price per item an... |
| `running_balance_check_calc` | 8 ($0.008) | Running balance checker for ledgers and statements. Enter an opening balance and up to 500 transactions in order, each with a signed amou... |
| `scope_change_order_calc` | 6 ($0.006) | Change-order impact tracker. Enter the original contract value and duration in days, an optional start date, and up to 100 changes with a... |
| `seat_true_up_calc` | 6 ($0.006) | Seat true-up calculator for subscriptions sold by the seat. Enter the contracted seats, the price per seat per month, the months remainin... |
| `service_credit_calc` | 7 ($0.007) | Service-level credit calculator. Enter the monthly fee, the minutes in the measured period (default 43,200, which is 30 days), downtime m... |
| `spc_run_rules_calc` | 10 ($0.010) | Control chart run-rule scanner. Enter up to 200 consecutive measurements and, if you have established limits, a center line and a sigma (... |
| `spend_cube_calc` | 9 ($0.009) | Spend cube summary for procurement analysts. Enter up to 500 spend lines, each with supplier, category, an optional department and an amo... |
| `subscription_retention_matrix_calc` | 8 ($0.008) | Subscription retention by signup cohort. Enter up to 500 customers with a start month and, for customers who left, the last month they we... |
| `supplier_ppm_calc` | 8 ($0.008) | Supplier quality scorecard from delivery data. Enter up to 100 suppliers with units delivered, units rejected and optionally the number o... |
| `tco_compare_calc` | 9 ($0.009) | Total cost of ownership comparison for up to 6 options over up to 15 years. For each option enter the upfront cost, the annual running co... |
| `time_to_value_calc` | 8 ($0.008) | Time-to-value analysis for customer onboarding. Enter up to 300 customers with a signup date and, if they have reached the value mileston... |
| `timesheet_invoice_lines_calc` | 9 ($0.009) | Turns up to 150 timesheet entries into invoice lines. Each entry has a date, person, optional project, optional task note, hours, an opti... |
| `unfilled_placeholder_scan` | 5 ($0.005) | Scans a drafted document (up to 20,000 characters) for leftover placeholders before it is sent. Finds {{double-brace}} fields, <<angle>>... |
| `usage_overage_bill_calc` | 8 ($0.008) | Usage-based billing calculator. Enter up to 12 meters, each with usage, an included allowance and either one flat overage price per unit... |
| `win_loss_reason_calc` | 6 ($0.006) | Win/loss analysis from closed deals. Enter up to 150 deals with an outcome of won or lost, a reason (text you choose, such as Price or Mi... |
| `work_order_aging_report` | 7 ($0.007) | Maintenance work order aging report for property managers. Enter up to 300 work orders (id, opened date, optional closed date, priority o... |
| `answer_vote_aggregate` | 6 ($0.006) | Aggregates several sampled answers to the same question (self-consistency, best-of-N, multi-model panels) into one decision. Answers are... |
| `citation_check` | 5 ($0.005) | A structural check for RAG answers that cite numbered sources. Paste the answer with markers such as [1], [2,3], [4-6] or [^7], and suppl... |
| `deadline_split` | 5 ($0.005) | Gives an agent or workflow runner per-step timeouts that add up to the total allowed time. Pass total_seconds (for example the remaining... |
| `email_reply_extract` | 5 ($0.005) | Cleans an email body before an agent reads or summarises it, so the model sees only what the person just wrote. Paste the plain-text body... |
| `feature_flag_bucket` | 5 ($0.005) | Decides which users, sessions or accounts get a feature, the way flag systems do, but reproducibly so an agent can plan or audit a rollou... |
| `history_trim_plan` | 6 ($0.006) | Plans how to shorten a long agent conversation before the next model call. Give the messages (OpenAI-style with tool_calls and role tool,... |
| `json_coerce_schema` | 6 ($0.006) | Takes a JSON value an LLM produced (or JSON text) and a JSON Schema and repairs the usual type slips before it reaches your code, then te... |
| `json_shrink_for_llm` | 5 ($0.005) | Agents often get API responses far larger than they want to put in a prompt. Give the JSON (value or text, up to 400,000 characters) and... |
| `jwks_check` | 6 ($0.006) | Checks a JWKS document (the JSON served at jwks_uri or /.well-known/jwks.json) before you publish it or trust it for token verification.... |
| `llm_refusal_detect` | 5 ($0.005) | A cheap gate for agent pipelines that need to know whether a model actually did the job. Paste a reply (up to 30,000 characters) and get... |
| `natural_sort` | 5 ($0.005) | Deterministic human-order sorting for lists an agent has to present or process: file names, chapter and section labels, version-like tags... |
| `oauth_metadata_check` | 6 ($0.006) | Validates the discovery JSON an MCP client or API agent reads before it starts an OAuth flow. Pass the document you already fetched (obje... |
| `pairwise_preference_stats` | 7 ($0.007) | Analyses head-to-head comparisons from an LLM-as-judge run, human A/B votes or an arena-style leaderboard. Give up to 1,000 comparisons {... |
| `pareto_front` | 5 ($0.005) | Cuts a list of candidates (models, vendors, configs, plans, prompts) down to the ones worth considering when several objectives conflict,... |
| `pass_at_k` | 5 ($0.005) | Computes the metrics used to report generative code and agent evaluations. For one problem give n (samples drawn) and c (samples that pas... |
| `pii_column_classify` | 6 ($0.006) | Screens a dataset before it is shared, uploaded to a model or exported. Pass up to 60 columns { name, samples } with up to 30 sample valu... |
| `prompt_prefix_cache_check` | 5 ($0.005) | Prompt caching only works when the start of the request is byte-identical to a recent one, and a single timestamp near the top silently d... |
| `record_merge_survivorship` | 6 ($0.006) | The merge step after dedupe or entity matching: you already know records 1 to 30 describe the same customer, product or company, and now... |
| `relative_date_parse` | 5 ($0.005) | Resolves the loose time phrases people give agents into exact dates, deterministically, so a scheduling or reminder workflow does not dep... |
| `rubric_aggregate` | 6 ($0.006) | Turns the raw output of an LLM-as-judge panel (or several samples of one judge) into a decision. Define up to 20 criteria with a weight,... |
| `safe_path_check` | 5 ($0.005) | Guards file tools used by AI agents. Give the path the model asked for and the absolute base directory it must stay inside. The path is r... |
| `shell_command_lint` | 6 ($0.006) | A pre-flight check for shell commands an agent is about to execute. The command line is tokenized with quote awareness (so text inside qu... |
| `text_edit_apply` | 6 ($0.006) | Applies a list of { old, new } replacements to a text the way coding agents' edit tools do, but tells the agent exactly what happened to... |
| `vector_store_size_calc` | 5 ($0.005) | Plans capacity for a retrieval or RAG index before you buy the machine or pick the plan. Give the number of vectors, the dimensions (for... |
| `changelog_extract` | 5 ($0.005) | Makes a CHANGELOG.md usable by an agent doing dependency upgrades or release notes. Pass the file text (up to 70,000 characters) in the K... |
| `ci_matrix_expand` | 5 ($0.005) | Shows precisely which jobs a CI matrix will run before you push. Pass the matrix as an object or JSON string: axes are the keys with arra... |
| `compose_service_lint` | 6 ($0.006) | Reviews a Docker Compose file you have converted to JSON (use yaml_json_convert on the YAML first) for the mistakes that cause breaches a... |
| `cookie_jar_match` | 5 ($0.005) | Debugs 'why is my session cookie missing' and 'which cookies does this request carry' without a browser. Pass the request url, the cookie... |
| `data_uri_codec` | 5 ($0.005) | Two jobs around data: URLs. encode: turn text (up to 100,000 characters) or base64 bytes into a data URI with the right media type, chars... |
| `did_parse` | 5 ($0.005) | Handles the identifier syntax that agent identity, verifiable credential and wallet workflows pass around. Give a DID (did:method:id) or... |
| `fixed_point_calc` | 6 ($0.006) | Embedded and DSP helper using exact integer (BigInt) maths. Describe a format as total_bits (2 to 64), frac_bits and signed (default true... |
| `gha_workflow_lint` | 6 ($0.006) | Security and hygiene review of a GitHub Actions workflow you have already converted to JSON (use yaml_json_convert on the YAML first; the... |
| `graphql_response_check` | 5 ($0.005) | Tells an agent what a GraphQL response actually means. GraphQL returns HTTP 200 even when parts or all of a request failed, so the answer... |
| `har_summary` | 6 ($0.006) | Makes a browser or proxy HAR capture (HTTP Archive 1.2, up to 300,000 characters and 3,000 entries) readable without loading it into a mo... |
| `hysteresis_control_sim` | 6 ($0.006) | Predicts how a bang-bang (hysteresis) controller behaves before you commit to a band width. Describe a heating or cooling device (the rat... |
| `junit_summary` | 5 ($0.005) | Reads the XML a test runner writes (JUnit, Maven Surefire, Gradle, pytest --junitxml, Jest and Vitest junit reporters, Go gotestsum, PHPU... |
| `k8s_manifest_lint` | 6 ($0.006) | Pre-apply review for Kubernetes manifests an agent generated or a repo contains. Pass up to 40 manifests as parsed JSON objects (convert... |
| `lcov_summary` | 5 ($0.005) | Reads the text of an lcov.info tracefile (from Jest, Vitest, c8, nyc, gcov, pytest-cov or any LCOV producer; up to 150,000 characters and... |
| `lorawan_frame_parse` | 6 ($0.006) | Explains a raw LoRaWAN radio frame without keys. Pass the PHYPayload as hex or base64 (the form network servers and packet forwarders log... |
| `mcu_timer_calc` | 5 ($0.005) | Firmware helper for the numbers you otherwise work out by hand. Mode timer: give the timer clock in Hz, the interrupt frequency (or perio... |
| `mqtt_packet_parse` | 6 ($0.006) | Explains what is on the wire when an IoT device or broker misbehaves. Paste hex from a packet capture, a serial log or a broker debug dum... |
| `ntp_packet_parse` | 5 ($0.005) | Explains an NTP or SNTP packet (RFC 5905) captured from a network trace, a device log or a test harness. Pass the packet as hex (48 bytes... |
| `problem_details_check` | 5 ($0.005) | Checks an HTTP API error response against RFC 9457, the standard error format that replaced RFC 7807. Pass the body (JSON object or strin... |
| `sarif_summary` | 6 ($0.006) | Turns a SARIF 2.1.0 report from CodeQL, Semgrep, ESLint, Trivy, Checkov or any other static-analysis tool into something an agent can act... |
| `sbom_summary` | 6 ($0.006) | Gives an agent or reviewer the shape of a software bill of materials without reading it. Pass a CycloneDX JSON (1.4 to 1.6) or SPDX 2.x J... |
| `sri_hash_calc` | 5 ($0.005) | Produces the integrity attribute for a script or stylesheet you serve from a CDN, and checks one you already have. Pass the file text in... |
| `terraform_plan_summary` | 6 ($0.006) | Reads the JSON of a Terraform or OpenTofu plan (terraform show -json plan.tfplan; up to 300,000 characters and 3,000 resource changes) an... |
| `web_vitals_grade` | 5 ($0.005) | Turns raw performance numbers from Lighthouse, PageSpeed Insights, CrUX or your own RUM into a verdict. Pass any of lcp, inp, cls, fcp, t... |
| `wifi_channel_plan` | 5 ($0.005) | Turns a Wi-Fi site scan into a channel recommendation. Pass the networks seen (channel, optional RSSI in dBm, optional width and SSID), t... |
| `water_discharge_monitor` | 10 ($0.010) | Latest measured streamflow (discharge, ft3/s) and gage height (ft) from USGS stream gauges near a point or for one USGS site number, with... |
| `water_flood_risk` | 20 ($0.020) | For a US point: NOAA river gauges within the radius with observed and forecast flood category (action, minor, moderate, major), stage and... |
| `water_drought_check` | 10 ($0.010) | Current U.S. Drought Monitor category for a county (5-digit FIPS, or a lat/lon resolved with the Census geocoder) or a state: percent of... |
| `water_quality_check` | 20 ($0.020) | Lab and field results from the national Water Quality Portal (state, tribal, federal and local monitoring) within a radius of a US point... |
| `water_compliance_check` | 10 ($0.010) | Look up wastewater and stormwater dischargers in EPA ECHO by NPDES permit ID, facility name and state, city and state, or a radius around... |
| `water_utility_lookup` | 10 ($0.010) | Find public water systems in a state by name or mailing city, or by PWSID, with population served, system type, primary water source (gro... |
| `water_reservoir_status` | 10 ($0.010) | Latest measured reservoir storage (acre-feet) and lake or reservoir water-surface elevation (ft, NGVD29 / NAVD88 / local datum) at USGS g... |
| `water_country_risk` | 10 ($0.010) | For up to 10 countries (ISO2 or ISO3 codes): the latest official values, each with its year, for water stress (FAO AQUASTAT, SDG 6.4.2),... |
| `water_search` | 5 ($0.005) | Two things in one call. (1) Search the WORLD WATER source registry (50+ water data sources worldwide with owner, coverage, licence, comme... |
| `bid_tabulation_water_calc` | 8 ($0.008) | Bid tabulation for unit-price bids on water-related work or supplies. Enter up to 40 bid items (item, quantity, unit) and up to 12 bidder... |
| `bill_audit_water_calc` | 10 ($0.010) | Re-computes a water or sewer utility bill from the meter readings and rate structure you supply and compares it to what was billed. Enter... |
| `bill_dispute_letter_build` | 9 ($0.009) | Drafts a plain-text billing dispute letter to a water or sewer utility from caller data. Enter the sender and utility names and address l... |
| `ccr_data_check` | 7 ($0.007) | Completeness and consistency check for the contaminant table of a Consumer Confidence Report, using fields you require. Enter up to 100 r... |
| `ccr_section_assemble` | 12 ($0.012) | Assembles the sections of a Consumer Confidence Report (annual drinking water quality report) draft from data you supply. Enter the syste... |
| `chain_of_custody_form_build` | 9 ($0.009) | Builds a chain-of-custody form and checks the hand-offs you record. Enter the project, collector, up to 50 samples (ID, description, coll... |
| `conservation_measure_rank_calc` | 8 ($0.008) | Ranks water conservation measures by the cost of each unit of water saved, using figures you supply. Enter up to 40 measures (name, annua... |
| `conservation_plan_build` | 10 ($0.010) | Builds a water conservation plan document from caller data. Enter the organization, baseline annual use with a unit label, a reduction go... |
| `contract_clause_checklist_water` | 8 ($0.008) | Checks a pasted contract or agreement text for the clause topics you say it should cover. Enter up to 20,000 characters of text and up to... |
| `dmr_data_format_calc` | 11 ($0.011) | Formats and checks monthly discharge monitoring data against limits that you supply. Enter the reporting month, up to 20 parameters (name... |
| `equipment_spec_compare_calc` | 10 ($0.010) | Compares equipment specification sheets against requirements you supply. Enter up to 40 requirement rows (spec name, rule of at-least, at... |
| `holding_time_check_calc` | 8 ($0.008) | Checks lab analysis timing against holding-time limits that you supply. Enter a map of analysis name to maximum hours (up to 40), an as-o... |
| `incident_report_water_build` | 8 ($0.008) | Builds a plain-text incident report draft for a water or wastewater event from caller data. Enter a title, location, start date and time,... |
| `lab_qc_check_calc` | 9 ($0.009) | Arithmetic checks on laboratory quality-control results against acceptance limits that you supply. Enter up to 100 duplicate pairs (analy... |
| `lab_test_order_build` | 9 ($0.009) | Builds a laboratory test order (analysis request) form from caller data. Enter the client, lab, project, order date, turnaround wording (... |
| `meter_read_validate_calc` | 7 ($0.007) | Validates a series of meter readings and turns them into usage per period. Enter up to 120 readings in date order (date, reading, optiona... |
| `rate_structure_compare_calc` | 9 ($0.009) | Compares what up to 5 water or sewer rate structures would cost at usage levels you choose. Each structure has a name, an optional fixed... |
| `reporting_calendar_build` | 8 ($0.008) | Generates a reporting or monitoring due-date calendar from frequencies you supply. Enter up to 20 reports, each with a name, a frequency... |
| `rfq_water_package_build` | 10 ($0.010) | Builds a request-for-quote (RFQ) package outline for water-related equipment or services from caller data. Enter the buyer, title, option... |
| `rights_filing_checklist_build` | 8 ($0.008) | Builds a status checklist for a water rights, permit or similar filing package from items you list. Enter a filing name, an optional juri... |
| `sample_label_sheet_build` | 6 ($0.006) | Builds plain-text sample bottle labels from caller data. Enter up to 60 labels, each with a sample ID, site, collection date and optional... |
| `sampling_cost_forecast_calc` | 8 ($0.008) | Forecasts laboratory and visit costs for a sampling program from frequencies and prices you supply. Enter up to 40 plan lines (site, para... |
| `sampling_schedule_build` | 9 ($0.009) | Generates a sampling visit schedule from frequencies you supply. Enter up to 40 plan lines, each with a site, a parameter, a frequency (d... |
| `service_quote_water_build` | 9 ($0.009) | Builds a priced service quote document for a water-related service business from caller data. Enter the company and customer names, an op... |
| `supplier_scorecard_water_calc` | 9 ($0.009) | Scores and ranks suppliers of water-related equipment or services from numbers you supply. Define up to 12 criteria, each with a weight,... |
| `chlorine_dose_calc` | 5 ($0.005) | Engineering-estimate dosing arithmetic for chlorine disinfection of water. Give the flow (MGD, gpm, m3/h, L/s or m3/day), the target resi... |
| `coagulant_dose_calc` | 6 ($0.006) | Engineering-estimate dosing arithmetic for coagulation in water treatment. Pick the coagulant (dry alum, liquid alum, liquid ferric chlor... |
| `cooling_tower_calc` | 6 ($0.006) | Engineering-estimate water balance for an evaporative cooling tower. Give the circulation rate and cooling range (US gpm and degrees F, o... |
| `ct_disinfection_calc` | 5 ($0.005) | Engineering-estimate contact-time math for chlorine and other disinfectant contact basins and pipes. Give the residual (mg/L), flow, and... |
| `et_irrigation_schedule` | 7 ($0.007) | Engineering-estimate irrigation planning from weather. Pass daily records (reference evapotranspiration ET0 in mm, or minimum and maximum... |
| `flume_flow_calc` | 5 ($0.005) | Engineering-estimate flow measurement math for standard Parshall flumes with throats from 1 inch to 8 feet. Give the throat width and eit... |
| `hardness_softener_calc` | 5 ($0.005) | Engineering-estimate hardness math. Give calcium and magnesium (mg/L as the ion) or total hardness as CaCO3; get hardness in mg/L and gra... |
| `leak_flow_estimate` | 6 ($0.006) | Engineering-estimate leak math for utilities and building managers. Mode orifice: flow through a hole from its diameter or area, the pres... |
| `manning_channel_calc` | 6 ($0.006) | Engineering-estimate uniform-flow math with Manning's equation. Pick a rectangular, trapezoidal, triangular or circular (partly full) sec... |
| `npsh_check` | 5 ($0.005) | Engineering-estimate cavitation margin for a water pump. Give the water temperature, site elevation, the static suction head (positive wh... |
| `nrw_audit_calc` | 8 ($0.008) | Engineering-estimate top-down water balance for a utility, in the style of the AWWA M36 and IWA water audit. Enter annual volumes (millio... |
| `pipe_parallel_split` | 6 ($0.006) | Engineering-estimate hydraulics for loops, bypasses and mixed-diameter mains. List the pipes (length, inside diameter, Hazen-Williams C,... |
| `pipe_size_select` | 5 ($0.005) | Engineering-estimate sizing helper for water mains, force mains and service lines. Give the design flow, Hazen-Williams C (default 130),... |
| `pump_operating_point` | 7 ($0.007) | Engineering-estimate pump selection math. Enter points from a pump curve (flow, head and optional efficiency in percent), the static head... |
| `pumping_energy_cost` | 6 ($0.006) | Engineering-estimate energy math for a pump or a pump station. List duty points (flow, head, hours per year, pump efficiency in percent),... |
| `rational_method_runoff` | 6 ($0.006) | Engineering-estimate peak runoff for small drainage areas. List surfaces with area and runoff coefficient C (the tool weights them into a... |
| `reservoir_mass_balance` | 8 ($0.008) | Engineering-estimate water-supply storage math. Give inflow volumes per time step (days, months or years; up to 1,200), the reservoir cap... |
| `saturation_index_calc` | 5 ($0.005) | Engineering-estimate calcium carbonate stability math for drinking water, cooling water and boilers. Give pH, temperature (C or F), TDS,... |
| `scs_cn_runoff` | 6 ($0.006) | Engineering-estimate stormwater runoff with the NRCS (SCS) curve number method. Give one or several storm depths and a curve number, or a... |
| `storage_tank_sizing` | 6 ($0.006) | Engineering-estimate planning math for elevated and ground storage tanks. Enter the average day demand, the maximum day demand (or a fact... |
| `tank_level_sim` | 7 ($0.007) | Engineering-estimate what-if for a storage tank filled by a constant-flow pump with on and off level setpoints. Give the tank area or dia... |
| `tiered_tariff_bill_calc` | 5 ($0.005) | Engineering-estimate bill math for increasing or decreasing block water rates. Give the usage and up to 12 tiers as { up_to, rate } (last... |
| `water_hammer_surge` | 7 ($0.007) | Engineering-estimate screening math for pressure surge in a single straight pipe. Give the pipe material (steel, ductile iron, cast iron,... |
| `water_unit_convert` | 5 ($0.005) | Engineering-estimate unit conversion for the water industry. Convert flows (MGD, mld, gpm, gph, gpd, cfs, cfm, L/s, L/min, m3/s, m3/h, m3... |
| `weir_flow_calc` | 6 ($0.006) | Engineering-estimate open-channel flow measurement math. Choose a rectangular sharp-crested weir (Francis with 0, 1 or 2 end contractions... |
| `sec_company_filings` | 5 ($0.005) | Returns the company's profile and its most recent EDGAR filings from the official SEC submissions API: form type, filing date, report dat... |
| `sec_company_concept` | 5 ($0.005) | Returns the values a company reported to the SEC for one XBRL concept, such as Revenues, NetIncomeLoss, Assets, StockholdersEquity or Ear... |
| `federal_register_search` | 5 ($0.005) | Searches published Federal Register documents (final rules, proposed rules, notices, presidential documents) through the official Federal... |
| `usaspending_award_search` | 10 ($0.010) | Searches federal prime awards (contracts, or grants) in the official USAspending.gov API. Filter by keyword, fiscal-year range and award... |
| `world_bank_indicator` | 5 ($0.005) | Returns a World Bank Open Data indicator series for a country (ISO2/ISO3 code, or 'WLD' for the world), for example NY.GDP.MKTP.CD (GDP),... |
| `eurostat_dataset` | 10 ($0.010) | Queries the Eurostat Statistics API for a dataset code such as nama_10_gdp, une_rt_m, prc_hicp_manr or nrg_bal_c. Pass dimension filters... |
| `osv_vuln_check` | 5 ($0.005) | Queries OSV.dev, the open vulnerability database, for known advisories (GHSA, CVE, PYSEC, RUSTSEC, GO and more) affecting a package at a... |
| `cisa_kev_check` | 5 ($0.005) | Checks CVE IDs (up to 50) against the CISA Known Exploited Vulnerabilities (KEV) catalog, or searches the catalog by vendor, product or k... |
| `cve_risk_brief` | 10 ($0.010) | For up to 10 CVE IDs, combines three keyless public sources: NVD (description, CVSS base score and severity, CWE, published/modified date... |
| `deps_dev_package` | 5 ($0.005) | Looks up a package on Google's open deps.dev service (npm, PyPI, Go, Maven, Cargo, NuGet). Without a version it lists published versions... |
| `npm_package_info` | 5 ($0.005) | Looks up a package on the public npm registry: latest (or requested) version, dist-tags, licence, description, homepage, repository, engi... |
| `pypi_package_info` | 5 ($0.005) | Looks up a project on PyPI through its public JSON API: version (latest or requested), summary, licence and licence classifiers, Requires... |
| `crates_package_info` | 5 ($0.005) | Looks up a Rust crate on crates.io: newest and max stable versions, number of versions, total and recent downloads, description, reposito... |
| `registry_package_lookup` | 5 ($0.005) | One call for the smaller public package registries: RubyGems (gem name), Packagist (vendor/package), NuGet (package id) and the Go module... |
| `endoflife_date_check` | 5 ($0.005) | Returns release cycles with release date, latest patch, support end, security (EOL) end and LTS flag from endoflife.date for a product sl... |
| `mcp_registry_search` | 5 ($0.005) | Searches the Official MCP Registry (registry.modelcontextprotocol.io, preview API) for servers by name or keyword. Returns name, descript... |
| `apis_guru_lookup` | 5 ($0.005) | Searches the APIs.guru open directory of machine-readable API definitions. Without provider, it lists matching provider domains for a key... |
| `usgs_earthquakes_query` | 5 ($0.005) | Queries the USGS ComCat earthquake catalog (FDSN event service). Filter by start/end time (default last 7 days), minimum magnitude, and e... |
| `nasa_eonet_events` | 5 ($0.005) | Lists natural events tracked by NASA's Earth Observatory Natural Event Tracker (EONET v3): open or closed events, optionally by category... |
| `noaa_space_weather` | 5 ($0.005) | Current space-weather state from NOAA's Space Weather Prediction Center public JSON feeds: the NOAA R (radio blackout), S (radiation stor... |
| `fdic_bank_lookup` | 5 ($0.005) | Searches FDIC-insured institutions in the FDIC BankFind API by name, state (2-letter) and active status, or by FDIC certificate number. R... |
| `cfpb_complaint_stats` | 10 ($0.010) | Counts complaints in the public CFPB Consumer Complaint Database for a search term and optional date range, with breakdowns by product, i... |
| `nhtsa_vin_decode` | 5 ($0.005) | Decodes a 17-character VIN through the NHTSA vPIC API: make, model, model year, trim, body class, vehicle type, drive type, engine cylind... |
| `nhtsa_recalls_lookup` | 5 ($0.005) | Looks up US vehicle safety recalls from NHTSA by make, model and model year, or by an NHTSA campaign number. Returns campaign number, man... |
| `cpsc_recalls_search` | 5 ($0.005) | Searches US Consumer Product Safety Commission recalls (SaferProducts.gov recall web service) by recall title words, product name, manufa... |
| `fema_disaster_declarations` | 5 ($0.005) | Lists federal disaster declarations from OpenFEMA (DisasterDeclarationsSummaries v2) filtered by two-letter state, incident type (Fire, F... |
| `treasury_fiscaldata_query` | 5 ($0.005) | Reads a curated set of US Treasury Fiscal Data datasets: debt_to_penny (total public debt), avg_interest_rates, exchange_rates (Treasury... |
| `wikidata_entity_lookup` | 5 ($0.005) | Searches Wikidata for entities by name (returns QID, label, description) or fetches one entity by QID with labels, description, aliases,... |
| `rest_countries_lookup` | 5 ($0.005) | Looks up countries via the open REST Countries API by ISO code (alpha-2/alpha-3), name, currency code or region. Returns official and com... |
| `rdap_domain_lookup` | 5 ($0.005) | Looks up a domain through RDAP (the standard successor to WHOIS) via the public rdap.org redirector to the registry's own RDAP server. Re... |
| `brreg_company_search` | 5 ($0.005) | Searches the Norwegian Central Coordinating Register for Legal Entities (Enhetsregisteret, Brønnøysund Register Centre) by name or looks... |
| `public_holidays_lookup` | 5 ($0.005) | Public holidays for a country (ISO alpha-2) and year via the open Nager.Date API (MIT licensed). Returns date, local and English name, wh... |
| `bank_of_canada_fx` | 5 ($0.005) | Daily Bank of Canada exchange rates for CAD against a foreign currency (USD, EUR, GBP, JPY, AUD, CHF, CNY, MXN, INR and others in the FX<... |
| `nasa_power_climatology` | 10 ($0.010) | Returns NASA POWER monthly climatology (long-term averages, annual column ANN) for any latitude/longitude: T2M (2 m air temperature C), T... |

