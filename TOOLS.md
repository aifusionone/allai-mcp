# Tools

Generated from the live `tools/list` and `/v1/pricing` of allai-api 0.1.35 (Dec 2, 2026). The live list is the source of truth: `https://allai-api.allaihq.workers.dev/v1/tools` (includes each tool's input schema).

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
