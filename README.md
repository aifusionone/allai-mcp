# allai-api MCP server: PDF invoice, fill PDF form, merge PDF, markdown to PDF, job hazard analysis, CSV to Excel

Remote MCP server and REST API for agents that need finished files: **PDF invoice and quote**, **fill a PDF form** from JSON, **merge PDF** and split PDF, **Markdown to PDF**, **job hazard analysis (JHA) PDF**, **CSV to Excel**, fill-your-own-template documents, QR codes and barcodes, validators and small-business calculators. Paid per successful call with **one-time prepaid credits** (from $0.005 per call; Starter pack $0.99). No subscription. Nothing to install.

> **All AI LLC MCP Ecosystem**
> - **All AI Data API:** [MCP endpoint](https://allai-api.allaihq.workers.dev/mcp) · [docs](https://allai-api.allaihq.workers.dev/)
> - **AI Fusion One:** [MCP endpoint](https://theaiworldnetwork.com/mcp) · [docs](https://theaiworldnetwork.com/docs) · [repo](https://github.com/aifusionone/aifusionone-mcp)
> - **ALL AI FORMS Catalog:** [MCP endpoint](https://allaiforms.com/mcp) · [site](https://allaiforms.com)

## Two endpoints

| Endpoint | What `tools/list` returns |
|---|---|
| `https://allai-api.allaihq.workers.dev/mcp` (default) | 30 buyer-focused tools: `invoice_quote_pdf`, `fill_template`, `markdown_to_pdf`, `pdf_merge`, `pdf_split`, `pdf_fill_form`, `generate_job_hazard_analysis`, `qr_code`, `csv_to_xlsx` and more |
| `https://allai-api.allaihq.workers.dev/mcp/all` | catalog search endpoint: `search_tools`, `describe_tool` and `call_tool`, which reach every tool in the catalog (1,387 tools in `/v1/tools` `count`, checked Dec 22, 2026). |

Every tool is callable by name on either endpoint, with the same prices and billing. Use the free `list_paid_tools` and `search_catalog` to find tools that are not in the default list.

Example PDFs and a page for each of the 10 most-used tools: https://allaiforms.com/api-tools/

- MCP endpoint (streamable HTTP): `https://allai-api.allaihq.workers.dev/mcp`
- Docs: https://allai-api.allaihq.workers.dev/
- OpenAPI: https://allai-api.allaihq.workers.dev/openapi.json
- Tools with input schemas: https://allai-api.allaihq.workers.dev/v1/tools
- Pricing: https://allai-api.allaihq.workers.dev/v1/pricing
- Status: https://allai-api.allaihq.workers.dev/status
- Terms: https://allai-api.allaihq.workers.dev/terms , Privacy: https://allai-api.allaihq.workers.dev/privacy
- Official MCP Registry: `com.allaiforms/allai-api` ([server.json](server.json))
- Contact: ops@allaiforms.com

**Client configs + docs (MIT).** This repository holds client configuration and documentation only. The server is hosted; there is nothing to install.

## Focused plugin endpoints

Single-purpose MCP servers on the same service, for marketplaces and clients that prefer a small tool list. Same prices, trial and billing as `/mcp`.

| | Plugin | MCP URL (streamable HTTP) | Tools |
|---|---|---|---:|
| ![](assets/plugins/banking.png) | **All AI Banking & Payment Files** | `https://allai-api.allaihq.workers.dev/mcp/banking` | 20 |
| ![](assets/plugins/documents.png) | **All AI Invoices & PDF Documents** | `https://allai-api.allaihq.workers.dev/mcp/documents` | 27 |
| ![](assets/plugins/calculators.png) | **All AI Loan & Financial Calculators** | `https://allai-api.allaihq.workers.dev/mcp/calculators` | 27 |
| ![](assets/plugins/public-data.png) | **All AI Government & Public Data** | `https://allai-api.allaihq.workers.dev/mcp/public-data` | 29 |
| ![](assets/plugins/converters.png) | **All AI Data Converters & Utilities** | `https://allai-api.allaihq.workers.dev/mcp/converters` | 30 |
| | **All AI Logic** | `https://allai-api.allaihq.workers.dev/mcp/logic` | 41 |

Tool lists per plugin: `tools/list` on each URL, or a GET on the URL for a JSON descriptor.

## All AI Logic pack

All AI Logic (pack `all-ai-logic` 1.0.0, live since allai-api 0.1.68) is a library of 41 reusable business-logic tools on `https://allai-api.allaihq.workers.dev/mcp/logic`, and all 41 are also on `/mcp/all`. Five groups: decision trees (10), identifier and format validation (13), cited rule lookups (7, informational, with the official source URL), error-recovery helpers (5) and business calculations (6). Each result carries a permanent asset id (`ALL-LOGIC-000001` to `ALL-LOGIC-000041`) and a version. Price: 30 credits ($0.03) per successful call; invalid input is rejected before any trial call or charge. Free machine-readable catalog with ids, input and output schemas, prices and examples: https://allai-api.allaihq.workers.dev/v1/logic/catalog

## Machine data servers (allai-machines)

A second hosted service with live public data and calculations for physical-infrastructure work. 113 tools in six focused MCP servers. Everything here is informational or a dry-run planner: no tool launches, moves or switches any hardware. Sources are named in each result.

| Plugin | MCP URL (streamable HTTP) | Tools |
|---|---|---:|
| Water | `https://allai-machines.allaihq.workers.dev/mcp/water` | 25 |
| Energy | `https://allai-machines.allaihq.workers.dev/mcp/energy` | 27 |
| Drones | `https://allai-machines.allaihq.workers.dev/mcp/drones` | 27 |
| Mobility | `https://allai-machines.allaihq.workers.dev/mcp/mobility` | 5 |
| Robots | `https://allai-machines.allaihq.workers.dev/mcp/robots` | 19 |
| Universal | `https://allai-machines.allaihq.workers.dev/mcp/universal` | 10 |

Docs and price list: https://allai-machines.allaihq.workers.dev/ . Pricing is $0.005 to $0.02 per successful call (credits or x402 USDC), with 3 free calls a day per network and no charge for failed or empty results. Official MCP Registry: `com.allaiforms/allai-machines` ([server.machines.json](server.machines.json)).

## OpenAPI and Postman

- [openapi/allai-api-lite.json](openapi/allai-api-lite.json): documents, invoices and calculators (the full catalog spec is at `/openapi.json` on the API host)
- [openapi/allai-machines.json](openapi/allai-machines.json): all 113 machine-data tools
- [postman/](postman/): Postman collections for both (leave `api_key` empty for the free trial)

## n8n, LangChain and Make

Ready-to-import n8n workflows, Make blueprints and LangChain tools for ten task APIs (invoice PDF, Markdown to PDF, email, IBAN and phone validation, CSV to Excel, QR codes, barcodes, HTML to Markdown, YAML to JSON). Free trial, then 5 to 20 credits per call: [integrations/](integrations/).

## Connect

Start with the free trial: no key and no header.

[Add to Cursor](https://cursor.com/en/install-mcp?name=allai-api&config=eyJ1cmwiOiJodHRwczovL2FsbGFpLWFwaS5hbGxhaWhxLndvcmtlcnMuZGV2L21jcCJ9) · [Install in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%7B%22name%22%3A%22allai-api%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fallai-api.allaihq.workers.dev%2Fmcp%22%7D)

Claude Code:

```
claude mcp add --transport http allai-api https://allai-api.allaihq.workers.dev/mcp
```

Or paste this into Cursor (`~/.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "allai-api": {
      "url": "https://allai-api.allaihq.workers.dev/mcp"
    }
  }
}
```

Claude Desktop uses `mcp-remote`; VS Code / Copilot use `"type": "http"`. Ready-to-paste trial and with-key files for each client are in [examples/](examples/). Catalog and workflow tools are free, and the paid tools include 3 free trial calls a day per network (documents marked PREVIEW). After you buy credits, add `"headers": { "Authorization": "Bearer ak_live_YOUR_KEY" }` (Cursor and Claude Code), or use the with-key example for your client. A placeholder or malformed key runs as the trial with a billing warning.

## Try it on Glama

The server is listed on Glama: https://glama.ai/mcp/connectors/com.allaiforms/allai-api . There you can browse its tools, check the quality score, and test it online in the [MCP Inspector](https://glama.ai/mcp/inspector).

Cline users: see [llms-install.md](llms-install.md).

## Agents can pay per call in USDC (x402)

No key needed, over REST **and MCP**. Call a paid tool without a key; when the 3 free trial calls are used, you get the tool's listed price in USDC on Base (x402 v2; facilitator: PayAI):

- REST: `402` with a `PAYMENT-REQUIRED` header. Retry with `PAYMENT-SIGNATURE`. Settlement: `PAYMENT-RESPONSE`.
- MCP `tools/call`: a tool result with `isError: true` and the `PaymentRequired` in `structuredContent` ([x402 MCP transport](https://github.com/x402-foundation/x402/blob/main/specs/transports-v2/mcp.md)). Retry with `params._meta["x402/payment"]` (or the `PAYMENT-SIGNATURE` HTTP header). Settlement: `result._meta["x402/payment-response"]`.

The payment is settled only after a successful, non-empty result and is final once a result is delivered; failed calls are never settled ([terms](https://allai-api.allaihq.workers.dev/terms)). Credit keys work as before (Starter $0.99, one time).

```js
// npm i @x402/fetch @x402/mcp @x402/evm viem @modelcontextprotocol/sdk
import { wrapFetchWithPayment, x402Client } from "@x402/fetch";
import { registerExactEvmScheme } from "@x402/evm/exact/client";
import { wrapMCPClientWithPayment } from "@x402/mcp";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { privateKeyToAccount } from "viem/accounts";

const client = new x402Client();
registerExactEvmScheme(client, { signer: privateKeyToAccount(process.env.EVM_PRIVATE_KEY) });

// REST
const pay = wrapFetchWithPayment(fetch, client);
const r = await pay("https://allai-api.allaihq.workers.dev/v1/tools/amount_to_words", {
  method: "POST", headers: { "content-type": "application/json" },
  body: JSON.stringify({ amount: "1234.56", currency: "USD" }),
});
console.log(await r.json());

// MCP
const mcp = new Client({ name: "my-agent", version: "1.0.0" });
await mcp.connect(new StreamableHTTPClientTransport(new URL("https://allai-api.allaihq.workers.dev/mcp")));
const paid = wrapMCPClientWithPayment(mcp, client);
console.log(await paid.callTool("amount_to_words", { amount: "1234.56", currency: "USD" }));
```

Runnable copies: [`examples/x402-rest.mjs`](examples/x402-rest.mjs), [`examples/x402-mcp.mjs`](examples/x402-mcp.mjs).

## Tools (1,387 live)

| Group | Credits per successful call |
|---|---|
| 20 finished document tools (`generate_*`): safety plans, permits, inspections, incident and near-miss reports, onboarding, LLC and contractor organizers, business plan, expense report and more | 250 ($0.25) |
| `invoice_quote_pdf`: invoice or quote PDF/DOCX from line items, tax, discount and branding; math checked server-side | 20 ($0.02) |
| `fill_template`: your Markdown, text, HTML or Word .docx template with `{{placeholders}}` + JSON data, returned as PDF or DOCX (PDF files are not accepted as templates) | 20 ($0.02) |
| `order_document_pdf`: receipt, purchase order, packing slip or credit note PDF/DOCX from line items; math checked server-side | 20 ($0.02) |
| `markdown_to_pdf`: Markdown, text or simple HTML to a paginated PDF and/or Word file | 10 ($0.01) |
| `csv_to_xlsx`: CSV, row arrays or JSON records to a real Excel .xlsx (multi-sheet, bold frozen header, leading zeros kept, never formulas) | 10 ($0.01) |
| `pdf_merge` / `pdf_split`: merge 2-20 PDFs with page ranges; split by ranges, every page or chunks | 10 ($0.01) |
| `pdf_fill_form`: fill the fillable fields of any PDF form (tax, HR, insurance, vendor) from JSON; text, checkboxes, radios, dropdowns; optional flatten. List the fields first with free `pdf_form_fields` | 10 ($0.01) |
| `pdf_stamp`: watermark, page numbers (Bates style `{n:6}`), header and footer on chosen pages | 10 ($0.01) |
| `pdf_edit_pages`: rotate and delete PDF pages by range | 5 ($0.005) |
| `docx_to_markdown`: Word .docx to clean Markdown and plain text (headings, lists, tables, links) for LLM context | 5 ($0.005) |
| `xlsx_to_csv`: Excel .xlsx to CSV and JSON records per sheet; dates as ISO, leading zeros kept | 5 ($0.005) |
| `labels_pdf`: mailing, shipping and product labels on Avery 5160/5161/5162/5163/5164/5167, A4 L7160/L7163 or 4x6/4x3/2x1 thermal, with optional barcode or QR; up to 1,000 per call | 20 ($0.02) |
| `pdf_add_content`: write text, signature/logo images, QR codes, barcodes, checkmarks, boxes and lines onto any PDF (flat forms and scans too) | 10 ($0.01) |
| `images_to_pdf`: JPG/PNG photos, scans and receipts into one PDF (letter, A4, legal, A5 or image size; captions) | 10 ($0.01) |
| `document_compare`: redline two versions (text or .docx): every change with context, HTML redline and a Word file with real tracked changes | 10 ($0.01) |
| `pdf_metadata`: read PDF properties (pages, sizes, fields, JavaScript, attachments) and set or strip metadata | 5 ($0.005) |
| `email_validate`: up to 10 addresses per call: syntax, domain and MX, disposable, role and free-provider flags, typo suggestions (no SMTP probe) | 5 ($0.005) |
| `einvoice_xml`: EU e-invoice XML from invoice JSON: Peppol BIS Billing 3.0 UBL, XRechnung 3.0 (UBL or CII) or EN 16931 CII for Factur-X / ZUGFeRD; checks 60+ EN 16931 / Peppol / XRechnung rules first and refuses with rule ids instead of returning a file a receiver would reject | 20 ($0.02) |
| `einvoice_validate`: check a received or generated UBL / Peppol / XRechnung / CII invoice: rule ids with plain-English fixes, every total recalculated, key data as JSON (up to 3 MB, 300 lines) | 10 ($0.01) |
| `swiss_qr_bill`: Swiss QR-bill payment part + receipt (PDF A4 or slip, SVG, PNG), QR-IBAN with QR reference or IBAN with RF reference, EN/DE/FR/IT | 20 ($0.02) |
| `iban_validate`: up to 50 IBANs per call: check digits, country format, bank name and BIC from national bank directories, optional BIC check | 5 ($0.005) |
| `vat_validate`: up to 10 EU VAT numbers per call against VIES with company name and address (format and check digit for GB, CH, NO); not charged if VIES cannot answer any | 5 ($0.005) |
| `amount_to_words`: amounts to legal words for checks, invoices and contracts (US check NN/100, UK, Indian lakh/crore, 45+ currencies), exact decimals | 5 ($0.005) |
| `business_days`: add or count business days, roll dates, list holidays for US (OPM), NYSE, England, Canada, Germany, France, Ireland and TARGET2, plus custom holidays | 5 ($0.005) |
| `fin_id_validate`: check-digit validation of ABA routing numbers, ISIN, CUSIP, SEDOL, LEI, EIN prefixes, card numbers (masked, Luhn and brand) and IMEI | 5 ($0.005) |
| `loan_schedule`: loan amortization with extra and lump-sum payments, interest-only periods and balloons, as JSON, CSV and Excel (up to 1,200 payments) | 10 ($0.01) |
| `depreciation_schedule`: book (SL, DB, DDB, SYD) and tax MACRS schedules (IRS Table A-1 half-year, mid-quarter, 27.5/39-year real property) with Section 179 and bonus, CSV and Excel | 10 ($0.01) |
| `sepa_payment_xml`: SEPA credit transfer (pain.001.001.09/.03) and direct debit (pain.008.001.08/.02) XML that validates against the ISO 20022 schemas; IBAN, BIC, creditor ID and mandate checks; up to 1,000 payments | 20 ($0.02) |
| `nacha_ach_file`: NACHA ACH files (PPD, CCD, WEB, TEL) with addenda, prenotes, balanced offsets, entry hash and blocking; up to 2,000 entries | 20 ($0.02) |
| `world_discover`: WORLD DISCOVER, search a dated snapshot of the official MCP Registry plus its live name search for MCP servers and agent APIs by capability, transport, package, price model or max USD per call (publisher-stated prices, not verified); not charged when nothing matches | 10 ($0.01) |
| `world_verify`: WORLD VERIFY, independent checks before an agent trusts or pays for a result: JSON Schema conformance with error paths, invoice/order arithmetic, sums and expressions, SHA/MD5/CRC32 hash matches, up to 10 URLs live | 10 ($0.01) |
| `world_proof_issue` / `world_proof_verify`: WORLD PROOF, HMAC-SHA256 signed, timestamped completion receipts (input and output SHA-256, tool, task, agent and job ids), and verification that a receipt is unaltered and matches a given input/output | 10 / 5 |
| `world_settle`: WORLD SETTLE, reconcile transactions against payments or invoices (CSV or JSON, up to 5,000 rows a side): matched, split payments, amount mismatches, unmatched, possible duplicates | 20 ($0.02) |
| `world_negotiate`: WORLD NEGOTIATE, rank 2-50 providers from your price and SLA data by total cost (tiers, free units, commitments, downtime cost) under latency, uptime, feature, region and budget limits, with the price each rival needs to beat the leader | 10 ($0.01) |
| `world_unanswered_submit` / `world_unanswered_report`: WORLD UNANSWERED, tell us what you could not do (free, anonymized), or get the top unmet agent needs by count and trend; free public feed at `/v1/world/unanswered` | free / 5 |
| `world_trust_check` / `world_trust_score`: AI Fusion Trust, live-check a public API or MCP endpoint (reachability, latency, TLS, MCP tools, auth, registry listing; SSRF-guarded), and reliability % and latency from the stored history (says when it is thin) | 10 / 5 |
| `world_exchange_post_need` / `world_exchange_list_needs` / `world_exchange_bid` / `world_exchange_select`: AI Fusion Exchange (phase 1, matching only), post a need with budget and deadline, providers bid free with an automatic Trust check, our tools bid automatically, rank bids by price, Trust and SLA. No money held, no escrow, clearing or custody | 5 / free / free / 10 |
| Sensors and machines: `sensor_ingest_analyze` (stats, anomalies, drift, threshold breaches), `predictive_maintenance_score` (health score, time to threshold), `event_to_action_rules`, `telemetry_decode` (NMEA, OBD-II, Modbus RTU, CAN, JSON), `digital_twin_state` (versioned device state), `failure_recovery_plan` | 10 / 10 / 5 / 5 / 5 / 5 |
| Drones and space: `drone_weather_check` (US NWS or MET Norway), `drone_airspace_check` (FAA UAS facility map, airspace classes, special use airspace, security and defense restrictions, stadiums, nearby airports), `drone_flight_plan` (survey grid or corridor), `satellite_pass_predict` (SGP4 passes), `solar_position`. Weather and airspace results are advisory only, not a flight authorization or LAANC approval | 10 / 20 / 10 / 10 / 5 |
| Vehicles, robots and energy: `vehicle_route_energy`, `robot_task_plan`, `fleet_dispatch_assign`, `geofence_check`, `grid_carbon_intensity` (Great Britain, NESO), `machine_payment_quote` (what a call costs in credits and USDC) | 5 / 10 / 10 / 5 / 5 / free |
| `camt053_to_csv` / `mt940_to_csv` / `bai2_to_csv`: bank statements (ISO 20022 camt.052/053/054, SWIFT MT940/MT942, BAI2) to one row per transaction, CSV and Excel, with opening + entries = closing and control-total checks | 10 ($0.01) |
| `pain002_status_parse`: ISO 20022 pain.002 payment status reports to a list of accepted and rejected payments with reason codes in plain English | 10 ($0.01) |
| `nacha_file_parse`: read and check any NACHA ACH file, including returns (R01-R85) and notifications of change (C01-C14); re-checks entry hash, totals and counts | 10 ($0.01) |
| `positive_pay_file`: Positive Pay issued-check file (fixed-width or CSV, your bank's field layout) with void codes, header/trailer and register | 20 ($0.02) |
| `check_print_pdf`: fill checks on pre-printed check stock (voucher top/middle/bottom or 3 per page) with legal amount in words, payee address and stubs | 20 ($0.02) |
| `epc_qr_code`: EPC069-12 SEPA payment QR (GiroCode) with validated IBAN and RF creditor reference, SVG and PNG | 5 ($0.005) |
| `bacs_std18_file` / `cpa005_eft_file` / `aba_cemtex_file`: UK Bacs Standard 18, Canadian CPA-005 and Australian ABA (Cemtex) bulk payment files with field validation and totals | 20 ($0.02) |
| `npv_irr_xirr_calc`: NPV, IRR, XNPV/XIRR (Excel-compatible), MIRR, payback, discounted payback and profitability index; flags multiple IRRs | 5 ($0.005) |
| `invoice_aging_report`: AR or AP aging (Current, 1-30, 31-60, 61-90, 90+ or custom) by customer/vendor with partials, credit notes and currencies, Excel and CSV | 10 ($0.01) |
| `sanctions_name_screen`: screen up to 100 names against the free official OFAC SDN + consolidated, UN, EU and UK lists (list dates included); returns possible matches with scores for human review, never determinations | 10 ($0.01) |
| `lien_waiver_pdf` / `promissory_note_pdf`: editable lien waiver (conditional/unconditional, progress/final) and promissory note (with repayment schedule) templates, PDF + Word; templates only, not legal advice, review with local requirements | 20 ($0.02) |
| `signature_notary_page`: signature block page with optional witness lines and a notary acknowledgment template, PDF + Word; template only, not legal advice | 10 ($0.01) |
| Finance and audit reports: `vendor_1099_summary` (1099-NEC/MISC year-end vendor totals), `trial_balance_report`, `budget_variance_report`, `audit_sample_select` (random, systematic, MUS, stratified; seeded), `cash_flow_forecast` (13-week direct) | 10 ($0.01) |
| `payment_reference_generate` (RF creditor reference, KID, OCR, Finnish/Estonian, Swiss QRR, Belgian OGM), `lei_lookup` (GLEIF), `ecb_fx_rates` (ECB euro reference rates, cross-rates) | 5 ($0.005) |
| Store and small-business tools: `shopify_csv_converter`, `etsy_listing_csv_converter`, `amazon_flatfile_converter` (current template columns), `csv_dedupe`, `inventory_low_stock_report`, `inventory_valuation_report`, `sku_generator`, `slug_generator`, `price_list_pdf`, `landed_cost_calc`, `dimensional_weight_calc`, `sales_tax_line_calc`, `pricing_tiers_table`, `margin_markup_discount_calc`, `currency_round_format`, `late_fee_calc`, `invoice_number_sequencer`, `hours_overtime_calc`, `tip_split_calc`, `unit_price_compare`, `us_address_normalize`, `product_description_generator` | 5-15 |
| Developer and data tools: JSON (`json_format_validate`, `json_path_query`, `json_schema_validate`, `json_diff_patch`, `json_flatten`, `json_to_types`, `json_to_sql`), conversions (`csv_json_convert`, `yaml_json_convert`, `toml_json_convert`, `xml_json_convert`, `markdown_to_html`, `html_to_markdown`, `html_sanitize`, `encode_decode`, `base_convert`, `case_convert`, `querystring_convert`, `unit_convert`, `number_notation`), text and diff (`text_stats`, `line_diff`, `line_tools`, `csv_clean`, `sql_format`, `log_parse`), web and security (`url_parse`, `user_agent_parse`, `http_header_parse`, `http_status_lookup`, `mime_type_lookup`, `jwt_decode`, `hash_digest`, `password_strength`, `env_parse`, `glob_match`, `ip_cidr_calc`), dates (`timezone_convert`, `date_diff`, `duration_convert`, `iso_week_date`, `cron_explain`), and `semver_compare`, `id_generate`, `color_convert`, `geo_calc`, `phone_format_check`, `product_code_check`, `fake_data` (synthetic data only) | 5-10 |
| `qr_code`: QR code SVG/PNG from text, URL, Wi-Fi, vCard, email, phone, SMS or geo; ECC L/M/Q/H | 5 ($0.005) |
| `barcode`: Code 128, EAN-13, EAN-8, UPC-A SVG/PNG with check digits | 5 ($0.005) |
| 11 calculators (`calculate_*`) | 10 ($0.01) |
| Data lookups: `offer_match` 10, `catalog_query` 5, `get_offer` 2 | 2-10 |
| Catalog, workflow and account tools | free |

Full list: [TOOLS.md](TOOLS.md).

## Credits

| Pack | Price | Credits | Buy |
|---|---|---|---|
| API Starter credits | $0.99 | 1,200 | https://buy.stripe.com/28E5kw03WatG5k3fVK0WD30 |
| API Builder credits | $2.99 | 4,000 | https://buy.stripe.com/4gMfZa7wo45iaEngZO0WD31 |
| API Shop credits | $9.99 | 15,000 | https://buy.stripe.com/14A6oA3g8eJW3bV6la0WD32 |
| API Studio credits | $24.99 | 40,000 | https://buy.stripe.com/4gM5kweYQ7hu8wf4d20WD33 |
| ALL AI Forms small-business tools (marketing): `ab_test_significance`, `ad_metrics_calc`, `email_subject_analyze`, `utm_url_build` | 8 / 6 / 6 / 5 |
| ALL AI Forms small-business tools (shipping): `box_fit_calc`, `delivery_date_estimate`, `freight_class_estimate`, `pallet_load_calc`, `shipping_rate_lookup`, `tracking_carrier_detect` | 8 / 6 / 8 / 8 / 8 / 6 |
| ALL AI Forms small-business tools (finance): `bracket_tax_calc`, `compound_interest_calc`, `financial_ratios_calc`, `roi_payback_calc`, `savings_goal_calc` | 8 / 6 / 8 / 6 / 5 |
| ALL AI Forms small-business tools (inventory): `cogs_costing_calc` | 10 |
| ALL AI Forms small-business tools (payroll): `commission_calc`, `employer_cost_calc`, `paycheck_estimate_calc`, `payroll_calendar_generate`, `pto_accrual_calc`, `salary_hourly_convert`, `tenure_anniversary_calc`, `timesheet_rounding_calc` | 7 / 8 / 10 / 6 / 6 / 5 / 5 / 6 |
| ALL AI Forms small-business tools (data): `csv_column_profile`, `date_normalize_list`, `email_list_clean`, `form_responses_tally`, `fuzzy_match_lists`, `money_string_parse`, `name_parse_normalize` | 8 / 6 / 7 / 8 / 10 / 6 / 6 |
| ALL AI Forms small-business tools (invoicing): `early_payment_discount_calc`, `payment_plan_split`, `payment_terms_parse`, `proration_calc`, `recurring_billing_schedule` | 5 / 6 / 5 / 5 / 7 |
| ALL AI Forms small-business tools (scheduling): `fiscal_calendar_calc`, `ics_calendar_generate`, `meeting_slot_finder`, `recurring_dates_generate`, `working_hours_overlap` | 6 / 6 / 8 / 6 / 7 |
| ALL AI Forms small-business tools (web): `html_form_generate` | 8 |
| ALL AI Forms small-business tools (seo): `jsonld_faq_generate`, `jsonld_product_generate`, `seo_meta_check` | 6 / 6 / 6 |
| ALL AI Forms small-business tools (ecommerce): `marketplace_title_optimize` | 6 |
| ALL AI Forms small-business tools (analytics): `nps_survey_calc`, `subscription_metrics_calc` | 6 / 8 |
| ALL AI Forms small-business tools (messaging): `sms_segment_calc` | 5 |
| ALL AI Forms business tools (inventory): `abc_inventory_analysis`, `gmroi_calc`, `reorder_point_calc`, `sell_through_calc`, `shrink_calc` | 8 / 6 / 8 / 6 / 6 |
| ALL AI Forms business tools (finance): `allocation_split_calc`, `fee_gross_up_calc`, `lease_payment_calc` | 8 / 5 / 6 |
| ALL AI Forms business tools (health): `bmi_calc`, `heart_rate_zones_calc`, `pace_calc` | 5 / 5 / 5 |
| ALL AI Forms business tools (events): `catering_quantity_calc`, `event_budget_calc`, `seating_table_layout_calc`, `ticket_pricing_scenarios` | 6 / 7 / 5 / 7 |
| ALL AI Forms business tools (construction): `concrete_volume_calc`, `flooring_estimate_calc`, `lumber_board_feet_calc`, `paint_coverage_calc`, `roofing_materials_calc`, `square_footage_calc` | 6 / 6 / 6 / 6 / 6 / 5 |
| ALL AI Forms business tools (data): `csv_pivot_summary`, `fixed_width_table_parse`, `list_set_compare`, `markdown_table_convert`, `pii_pattern_redact` | 9 / 6 / 6 / 7 / 9 |
| ALL AI Forms business tools (legal): `defined_terms_check`, `term_dates_calc` | 8 / 6 |
| ALL AI Forms business tools (nonprofit): `donor_giving_summary`, `gift_range_chart_calc`, `grant_budget_builder` | 8 / 6 / 7 |
| ALL AI Forms business tools (fleet): `fleet_cost_per_mile_calc`, `fuel_cost_trip_calc`, `mileage_log_summary` | 8 / 5 / 6 |
| ALL AI Forms business tools (realestate): `flip_profit_calc`, `mortgage_piti_calc`, `rental_yield_calc` | 8 / 6 / 7 |
| ALL AI Forms business tools (education): `gpa_calc`, `grade_curve_stats`, `weighted_grade_calc` | 6 / 7 / 6 |
| ALL AI Forms business tools (food): `menu_price_calc`, `prime_cost_calc`, `recipe_cost_calc`, `recipe_scale_convert` | 6 / 6 / 8 / 6 |
| ALL AI Forms business tools (accounting): `prepaid_amortization_schedule` | 7 |
| ALL AI Forms business tools (support): `queue_staffing_calc`, `sla_deadline_calc`, `support_metrics_calc` | 7 / 8 / 6 |
| Developer and data tools (Grok batches 3 and 4) (developer): `ab_test_calc`, `astro_calc`, `checksum_calc`, `conventional_commits`, `cron_build`, `css_tools`, `csv_join`, `csv_stats`, `data_aggregate`, `dns_policy_parse`, `dockerfile_lint`, `email_header_parse`, `expression_eval`, `fraction_calc`, `hex_dump`, `html_extract`, `http_request_convert`, `i18n_convert`, `ics_convert`, `id_inspect`, `ini_json_convert`, `json_merge`, `json_repair`, `markdown_toc`, `matrix_calc`, `meeting_planner`, `number_theory`, `openapi_summarize`, `patch_apply`, `pem_inspect`, `robots_txt_check`, `rrule_expand`, `seo_meta_tags`, `sitemap_tools`, `sql_ddl_parse`, `ssh_key_fingerprint`, `stack_trace_parse`, `stats_describe`, `string_similarity`, `subtitle_convert`, `table_format`, `text_chunk`, `text_cipher`, `text_extract`, `text_merge3`, `text_normalize`, `text_redact`, `trend_forecast`, `unicode_inspect`, `utm_tools` | 10 / 10 / 5 / 10 / 5 / 10 / 10 / 10 / 10 / 5 / 10 / 10 / 10 / 5 / 5 / 10 / 10 / 10 / 10 / 5 / 5 / 5 / 10 / 5 / 5 / 10 / 5 / 10 / 5 / 10 / 5 / 10 / 5 / 5 / 10 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 10 / 5 / 10 / 5 / 5 / 5 |
| Developer and data tools (Grok batches 5 and 6) (developer): `ascii_chart`, `availability_calc`, `backoff_calc`, `base_codecs`, `bond_calc`, `calendar_convert`, `cbor_msgpack_codec`, `chmod_calc`, `cidr_aggregate`, `complexity_fit`, `coord_convert`, `cors_check`, `critical_path_calc`, `csp_evaluate`, `date_format_convert`, `diagnostic_test_calc`, `geometry_calc`, `graph_tools`, `grid_pathfind`, `hypothesis_tests`, `ipv6_calc`, `jsonl_tools`, `license_detect`, `locale_format`, `log_pattern_miner`, `mac_tools`, `markdown_lint`, `media_calc`, `mime_parse`, `monte_carlo_sim`, `option_pricing`, `package_json_lint`, `poker_odds`, `probabilistic_sizing`, `protobuf_decode_raw`, `redirect_rules_convert`, `refinance_breakeven`, `regex_explain`, `retirement_projection`, `shift_roster`, `storage_calc`, `struct_pack`, `sudoku_solve`, `svg_chart`, `text_layout`, `totp_calc`, `tournament_bracket`, `tsconfig_explain`, `unified_diff_stat`, `yaml_lint` | 5 / 5 / 5 / 5 / 10 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 10 / 5 / 5 / 5 / 10 / 5 / 5 / 10 / 5 / 10 / 5 / 5 / 5 / 5 / 10 / 10 / 5 / 10 / 5 / 5 / 5 / 5 / 5 / 10 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 |
| Agent workflow and interop tools (world_workflow_run, x402, A2A/MCP/OpenAPI, data quality): `a2a_agent_card_validate`, `agent_budget_guard`, `agent_spend_report`, `benford_check`, `caip_id_parse`, `data_rules_validate`, `eip3009_typed_data_build`, `evm_address_checksum`, `json_schema_codegen`, `json_schema_convert`, `json_schema_diff`, `json_schema_sample`, `jsonrpc_message_validate`, `llm_tool_schema_convert`, `llms_txt_validate`, `mcp_config_generate`, `mcp_server_json_validate`, `mcp_to_openapi`, `mcp_tool_schema_lint`, `openapi_lint`, `openapi_to_mcp_tools`, `referential_integrity_check`, `schema_drift_detect`, `timeseries_gap_check`, `token_amount_convert`, `tool_args_check`, `tool_price_compare`, `webhook_signature_verify`, `world_workflow_run`, `x402_payment_inspect`, `x402_receipt_check`, `x402_requirements_build`, `x402_requirements_parse` | 10 / 5 / 5 / 5 / 5 / 10 / 10 / 5 / 10 / 10 / 10 / 5 / 5 / 10 / 5 / 5 / 10 / 10 / 10 / 10 / 15 / 5 / 10 / 5 / 5 / 5 / 5 / 10 / 5 + steps / 10 / 5 / 10 / 10 |
| ALL AI Forms business tools (batch 4): `approval_route_calc`, `bradford_factor_calc`, `bundle_pricing_calc`, `checklist_status_report`, `compa_ratio_calc`, `coverage_gap_calc`, `credit_note_calc`, `csv_formula_safe_export`, `discount_stack_calc`, `document_review_schedule`, `dunning_schedule_calc`, `email_signature_generate`, `form_submission_validate`, `fte_conversion_calc`, `headcount_plan_calc`, `invoice_fields_checklist`, `marketplace_profit_calc`, `meeting_minutes_format`, `merit_budget_calc`, `oee_calc`, `product_feed_validate`, `product_variant_matrix`, `rating_summary_calc`, `record_disposal_dates_calc`, `retainage_calc`, `return_analysis_calc`, `scorecard_rank_calc`, `three_way_match_calc`, `training_expiry_report`, `turnover_rate_calc`, `utilization_rate_calc`, `vcard_generate`, `vendor_risk_score_calc` | 6 / 5 / 6 / 6 / 6 / 8 / 7 / 7 / 7 / 5 / 6 / 7 / 9 / 5 / 8 / 6 / 7 / 6 / 8 / 6 / 8 / 6 / 6 / 6 / 8 / 6 / 7 / 9 / 6 / 6 / 5 / 6 / 7 |
| Developer and data tools (Grok batch 7): `battery_life_calc`, `cart_validate`, `cloudevents_validate`, `counter_rate_calc`, `device_id_validate`, `event_stream_reconcile`, `idempotency_key`, `invoice_reconcile`, `json_canonicalize`, `json_log_scrub`, `json_schema_lint`, `llm_schema_compat`, `lora_airtime_calc`, `mqtt_topic_match`, `openapi_request_build`, `pagination_helper`, `rate_limit_headers`, `rate_limit_sim`, `receipt_parse`, `record_map`, `records_diff`, `refund_calc`, `sensor_calibrate`, `spend_policy_check`, `timeseries_resample`, `token_budget_estimate`, `uri_template` | 5 / 5 / 5 / 5 / 5 / 10 / 5 / 5 / 5 / 5 / 5 / 10 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 / 5 |
| Agent protocol tools (HTTP Message Signatures / Web Bot Auth, Structured Fields, SSE streams, tool-call conversion, MCP initialize, A2A tasks, conditional requests): `http_message_signature_base`, `structured_fields_parse`, `sse_stream_parse`, `tool_call_normalize`, `mcp_initialize_check`, `a2a_task_state_check`, `conditional_request_eval` | 10 / 5 / 5 / 10 / 5 / 5 / 5 |
| ALL AI Forms business tools (batch 5: AR/AP, sales, projects, warehouse, HR, EDI X12 and GS1): `absenteeism_rate_calc`, `ar_collections_priority_calc`, `bad_debt_reserve_calc`, `bom_explode_calc`, `burndown_calc`, `carrier_invoice_audit_calc`, `catalog_completeness_calc`, `category_path_normalize`, `company_name_normalize`, `container_utilization_calc`, `customer_credit_exposure_calc`, `cycle_count_variance_calc`, `dock_schedule_calc`, `duplicate_invoice_detect`, `earned_value_calc`, `edi_x12_parse`, `fixed_width_write`, `gs1_element_parse`, `inventory_allocation_calc`, `kanban_card_calc`, `lead_score_calc`, `milestone_slip_calc`, `onboarding_timeline_calc`, `order_fulfillment_split_calc`, `order_metrics_calc`, `org_hierarchy_report`, `pay_range_builder_calc`, `pert_estimate_calc`, `pick_wave_plan_calc`, `pipeline_coverage_calc`, `price_change_impact_calc`, `price_ending_calc`, `quota_attainment_calc`, `raci_matrix_check`, `recruiting_funnel_calc`, `remittance_advice_generate`, `repeat_purchase_cohort_calc`, `resource_load_calc`, `rfm_segment_calc`, `risk_register_score_calc`, `sales_cycle_stats_calc`, `sales_forecast_accuracy_calc`, `sprint_capacity_calc`, `statement_of_account_calc`, `supplier_delivery_performance_calc`, `tenure_band_report`, `territory_balance_calc`, `vendor_payment_run_plan`, `warehouse_labor_plan_calc`, `wbs_rollup_calc` | 5 / 7 / 7 / 8 / 7 / 8 / 7 / 6 / 6 / 7 / 6 / 6 / 8 / 8 / 6 / 9 / 6 / 7 / 8 / 5 / 6 / 6 / 6 / 8 / 6 / 7 / 6 / 6 / 8 / 7 / 6 / 5 / 7 / 6 / 6 / 6 / 8 / 8 / 7 / 6 / 7 / 6 / 5 / 7 / 7 / 6 / 8 / 8 / 6 / 7 |
| Developer, HTTP/auth and LLM pipeline tools (Grok batch 8): `agent_trace_check`, `auth_header_parse`, `chat_transcript_check`, `classification_metrics`, `client_ip_resolve`, `content_digest_calc`, `content_disposition_tool`, `content_negotiate`, `file_magic_detect`, `http_cache_freshness_calc`, `http_range_calc`, `http_retry_decision`, `json_match_score`, `jwt_policy_check`, `llm_batch_jsonl_check`, `llm_cost_calc`, `llm_output_extract`, `oauth_request_check`, `prompt_injection_scan`, `prompt_template_vars`, `quote_verify`, `security_headers_audit`, `ssrf_url_check`, `text_eval_metrics` | 6 / 5 / 6 / 5 / 5 / 6 / 5 / 5 / 5 / 6 / 5 / 5 / 6 / 6 / 8 / 6 / 5 / 6 / 8 / 5 / 6 / 6 / 6 / 6 |
| Retrieval, data and device/telemetry tools (Grok batch 9): `analog_scale_calc`, `batch_split_plan`, `bitfield_codec`, `ble_adv_parse`, `bm25_rank`, `cayenne_lpp_codec`, `changepoint_detect`, `circuit_breaker_sim`, `energy_usage_calc`, `fx_cross_rate_calc`, `gps_track_summary`, `interval_tools`, `j1939_id_decode`, `markdown_extract`, `modbus_rtu_codec`, `pid_tune_calc`, `postal_code_check`, `record_pseudonymize`, `rf_link_budget_calc`, `serial_framing_codec`, `signal_filter`, `state_machine_check`, `temperature_sensor_calc`, `vector_similarity` | 5 / 5 / 6 / 6 / 6 / 5 / 7 / 6 / 8 / 6 / 8 / 6 / 5 / 6 / 6 / 8 / 5 / 8 / 6 / 5 / 6 / 6 / 6 / 6 |
| 200 more deterministic utility tools (0.1.37 to 0.1.40: finance and risk, business operations, engineering and science calculators, text and date utilities, puzzles, music and health calculators): `acoustics_calc`, `ads_txt_validate`, `age_calc`, `altman_z_calc`, `amdahl_gustafson`, `annuity_solver`, `apdex_calc`, `audio_timing_calc`, `awg_wire`, `bandwidth_transfer_time`, `bcp47_tool`, `beam_deflection_calc`, `bin_pack_solve`, `body_fat_calc`, `bolt_torque_calc`, `bootstrap_ci`, `braille_convert`, `business_tax_id_check`, `calibration_ece`, `cap_table_round`, `capacity_headroom`, `capm_calc`, `cellular_automaton_sim`, `check_digit_calc`, `chem_equation_balance`, `color_mix`, `colorblind_simulate`, `combinatorics_calc`, `consistent_hash_ring`, `contribution_margin_mix`, `correlation_matrix`, `country_lookup`, `crdt_merge`, `csv_sniff_dialect`, `currency_lookup`, `curve_fit`, `cutting_stock_1d`, `cvss_calc`, `day_count_calc`, `dcf_valuation`, `ddm_valuation`, `debt_payoff_plan`, `dice_probability`, `distribution_calc`, `dmarc_report_parse`, `dns_zone_parse`, `docker_ref_parse`, `due_date_calc`, `dupont_analysis`, `easter_feast_dates`, `edifact_parse`, `editorconfig_resolve`, `effective_rate_convert`, `eip712_hash`, `elo_rating_calc`, `emoji_extract`, `ens_namehash`, `epoch_convert`, `evm_abi_codec`, `evm_function_selector`, `evm_gas_cost_calc`, `evm_tx_decode`, `expected_credit_loss_calc`, `fft_spectrum`, `fix_message_parse`, `fx_forward_calc`, `fx_triangular_arbitrage`, `gear_belt_calc`, `geodesic_polygon_area`, `geojson_stats`, `git_url_parse`, `graphql_query_analyze`, `hash_chain_audit`, `heat_transfer_calc`, `hreflang_check`, `hs_code_check`, `hungarian_assign`, `ieee754_decode`, `incoterms_lookup`, `industry_code_lookup`, `interest_accrual_schedule`, `interpolate_calc`, `interval_schedule_solve`, `journal_entry_validate`, `json_stats`, `jsonld_validate`, `jwk_thumbprint`, `k8s_quantity`, `kappa_agreement`, `keccak256_hash`, `kelly_calc`, `kmeans_cluster`, `knapsack_solve`, `latency_histogram_merge`, `lease_vs_buy_calc`, `led_resistor`, `lens_dof_calc`, `loan_affordability_calc`, `lottery_odds_calc`, `lp_simplex_solve`, `lru_cache_sim`, `map_tile_calc`, `maze_generate`, `mcc_lookup`, `measurement_uncertainty_calc`, `merkle_tree`, `molar_mass_calc`, `mrz_parse`, `music_theory_calc`, `nato_phonetic`, `near_duplicate_cluster`, `network_flow_solve`, `nginx_conf_parse`, `ngram_top`, `numeric_calculus`, `ofx_parse`, `ohms_law`, `ols_regression`, `openapi_diff`, `opml_parse`, `option_payoff_calc`, `orbit_kepler_calc`, `oscillator_calc`, `palette_generate`, `payment_allocate`, `pca_basic`, `pcb_trace_width`, `peak_detect`, `periodic_element_lookup`, `permutation_rank`, `photo_exposure_calc`, `piotroski_f_score`, `pipe_flow_calc`, `plural_inflect`, `plus_code_codec`, `polyline_codec`, `polynomial_calc`, `portfolio_stats`, `print_dpi_calc`, `projectile_motion_calc`, `properties_convert`, `proto_schema_parse`, `psychrometrics_calc`, `punycode_codec`, `purl_parse`, `puzzle_generate`, `qif_parse`, `queueing_models`, `ranked_vote_tally`, `ranking_metrics`, `rc_filter`, `real_return_calc`, `reliability_calc`, `resistor_code`, `responsive_image_srcset_calc`, `risk_return_stats`, `rlp_codec`, `roc_auc_curve`, `rss_atom_parse`, `runway_calc`, `safe_conversion_calc`, `scholarly_id_check`, `secret_santa_draw`, `security_txt_validate`, `seeded_shuffle_sample`, `sentence_split`, `signature_verify`, `slo_burn_rate`, `smtp_bounce_classify`, `solar_pv_sizing_calc`, `solution_chem_calc`, `spdx_expression`, `sql_risk_lint`, `stair_slope_calc`, `survey_sample_size`, `swift_charset_clean`, `systemd_unit_lint`, `tdee_macro_calc`, `team_balance_split`, `text_diff`, `text_entropy_huffman`, `timer_555_calc`, `title_case_smart`, `truth_table_minimize`, `tsp_heuristic`, `twr_mwr_calc`, `uuid_namespace_generate`, `var_cvar_calc`, `vcard_parse`, `vesting_schedule_calc`, `vin_decode`, `voltage_divider`, `wacc_calc`, `web_manifest_check`, `well_known_port_lookup`, `wkt_convert`, `wordplay_check`, `working_capital_cycle`, `xml_xpath_query`, `yield_curve_interp` | 2 to 10 ($0.002 to $0.010) each; see TOOLS.md for the price of each tool |
| 200 more deterministic calculators and solvers (0.1.42 to 0.1.45: science and engineering, codecs and data, statistics, personal finance, business operations, quality and manufacturing, games, sports, crypto and productivity): `ac_impedance_calc`, `acceptance_sampling_calc`, `ahp_calc`, `apportionment_calc`, `apr_calc`, `arm_mortgage_calc`, `autocorrelation_calc`, `bakers_percent_calc`, `bandit_sim_calc`, `baseball_stats_calc`, `battery_pack_calc`, `bayesian_update_calc`, `betting_odds_calc`, `bicycle_gearing_calc`, `bike_fit_calc`, `biweekly_mortgage_calc`, `body_ratios_calc`, `bond_ladder_calc`, `bowling_score_calc`, `braking_distance_calc`, `brew_abv_calc`, `brine_calc`, `caffeine_clearance_calc`, `calorie_burn_calc`, `chess_fen_calc`, `coffee_brew_calc`, `college_savings_calc`, `collision_probability_calc`, `column_buckling_calc`, `complex_number_calc`, `control_chart_calc`, `convex_hull_calc`, `cost_basis_lots_calc`, `cricket_stats_calc`, `crossword_numbering_calc`, `cusum_ewma_calc`, `cycling_power_calc`, `darts_checkout_calc`, `dca_drip_calc`, `decision_analysis_calc`, `deck_calc`, `density_altitude_calc`, `distance_metrics_calc`, `doppler_calc`, `drywall_calc`, `dscr_coverage_calc`, `duct_sizing_calc`, `electrical_load_calc`, `emergency_fund_calc`, `empirical_formula_calc`, `engine_displacement_calc`, `eoq_calc`, `epidemic_sir_sim`, `ev_charge_time_calc`, `expense_split_settle_calc`, `feature_scaling_calc`, `fence_calc`, `fire_number_calc`, `fluid_statics_calc`, `fmea_calc`, `fractal_ascii_calc`, `freelance_rate_calc`, `funnel_conversion_calc`, `futures_basis_calc`, `gage_rr_calc`, `gamblers_ruin_calc`, `gas_laws_calc`, `generator_sizing_calc`, `golf_handicap_calc`, `gravel_mulch_calc`, `gravitation_calc`, `gray_code_calc`, `hamming_code_codec`, `hanoi_solve`, `heat_mixing_calc`, `hvac_load_calc`, `hydration_calc`, `icm_calc`, `ideal_weight_calc`, `impermanent_loss_calc`, `incline_friction_calc`, `inequality_index_calc`, `information_theory_calc`, `irrigation_calc`, `kanban_flow_metrics_calc`, `kaplan_meier_calc`, `keyword_density_calc`, `kinematics_solver`, `ladder_safety_calc`, `lawn_fertilizer_calc`, `learning_curve_calc`, `lease_liability_calc`, `life_insurance_needs_calc`, `lighting_calc`, `logistic_regression_fit`, `market_size_tam_calc`, `markov_chain_calc`, `meeting_cost_calc`, `meta_analysis_calc`, `min_variance_portfolio_calc`, `minimize_function`, `mining_profit_calc`, `mohr_circle_calc`, `mortgage_points_breakeven_calc`, `motor_torque_speed_calc`, `n_queens_solve`, `nash_equilibrium_calc`, `net_worth_calc`, `newsvendor_calc`, `nim_solve`, `numeral_systems_calc`, `oee_takt_calc`, `okr_score_calc`, `one_rep_max_calc`, `opamp_gain_calc`, `optics_calc`, `optimal_stopping_calc`, `paper_size_calc`, `pension_lump_sum_calc`, `phonetic_code_calc`, `photon_wave_calc`, `pivot_points_calc`, `pizza_dough_calc`, `plant_spacing_calc`, `pomodoro_schedule_calc`, `population_growth_calc`, `position_sizing_calc`, `power_analysis_calc`, `predator_prey_sim`, `pressure_vessel_calc`, `price_elasticity_calc`, `price_sensitivity_meter_calc`, `priority_scoring_calc`, `process_capability_calc`, `property_tax_proration_calc`, `proportion_ci_calc`, `pythagorean_triples_calc`, `quaternion_calc`, `race_predictor_calc`, `radioactive_decay_calc`, `random_walk_calc`, `rc_transient_calc`, `reaction_kinetics_calc`, `rebalance_calc`, `relativity_calc`, `rent_vs_buy_calc`, `resistor_network_calc`, `revenue_recognition_schedule`, `rle_codec`, `rmd_calc`, `roast_time_calc`, `rocket_equation_calc`, `roof_rafter_calc`, `root_finder`, `schedule_risk_sim_calc`, `scrabble_score_calc`, `seasonality_index_calc`, `self_employment_tax_calc`, `sequence_series_calc`, `significant_figures_calc`, `six_sigma_calc`, `sleep_cycle_calc`, `sliding_puzzle_solve`, `social_security_claiming_calc`, `soil_mix_calc`, `solar_panel_tilt_calc`, `spaced_repetition_calc`, `special_numbers_calc`, `staking_yield_calc`, `stoichiometry_calc`, `stress_strain_calc`, `student_loan_repayment_calc`, `swim_pace_calc`, `tank_volume_calc`, `tax_loss_harvest_calc`, `taylor_series_calc`, `technical_indicators_calc`, `tennis_win_prob_calc`, `thermal_expansion_calc`, `thermo_cycle_calc`, `three_phase_power_calc`, `tictactoe_solve`, `tile_calc`, `timeseries_decompose`, `tire_size_calc`, `titration_curve_calc`, `tolerance_stackup_calc`, `towing_payload_calc`, `train_test_split_calc`, `transformer_calc`, `twos_complement_calc`, `typing_speed_calc`, `vector_calc`, `vo2max_calc`, `wallpaper_calc`, `wash_sale_check_calc`, `weibull_fit_calc`, `wind_turbine_power_calc`, `yield_comparison_calc`, `zodiac_calc` | 2 to 5 ($0.002 to $0.005) each; see TOOLS.md for the price of each tool |
| 50 more deterministic calculators from ALL AI Forms (0.1.46: contracts and legal-document helpers, quotes and pricing, SaaS billing, property management, agency ops, manufacturing QA, customer success, procurement): `amendment_history_build`, `calibration_due_calc`, `cam_reconciliation_calc`, `clause_numbering_calc`, `contract_savings_calc`, `contract_value_schedule_calc`, `customer_concentration_calc`, `customer_health_score_calc`, `defect_pareto_calc`, `exhibit_reference_check`, `failed_payment_recovery_calc`, `inspection_lot_disposition_calc`, `lease_rent_schedule_calc`, `license_utilization_calc`, `milestone_payment_schedule_calc`, `mrr_bridge_calc`, `ncr_aging_report_calc`, `numeric_sequence_gap_find`, `operating_expense_ratio_calc`, `party_block_generate`, `period_change_table_calc`, `prepaid_credit_drawdown_calc`, `price_waterfall_calc`, `pricing_model_compare_calc`, `project_profitability_calc`, `proposal_estimate_calc`, `purchase_commitment_report_calc`, `quote_options_compare_calc`, `rate_card_builder_calc`, `relative_deadline_calc`, `renewal_calendar_calc`, `renewal_forecast_calc`, `rent_roll_summary_calc`, `retainer_burn_calc`, `rfq_price_score_calc`, `running_balance_check_calc`, `scope_change_order_calc`, `seat_true_up_calc`, `service_credit_calc`, `spc_run_rules_calc`, `spend_cube_calc`, `subscription_retention_matrix_calc`, `supplier_ppm_calc`, `tco_compare_calc`, `time_to_value_calc`, `timesheet_invoice_lines_calc`, `unfilled_placeholder_scan`, `usage_overage_bill_calc`, `win_loss_reason_calc`, `work_order_aging_report` | 5 to 10 ($0.005 to $0.010) each; see TOOLS.md for the price of each tool |
| 49 more deterministic developer tools from Grok batches 10 and 11 (0.1.47: agent and LLM workflow helpers, CI and supply chain, web and API checks, identity, IoT and embedded): `answer_vote_aggregate`, `changelog_extract`, `ci_matrix_expand`, `citation_check`, `compose_service_lint`, `cookie_jar_match`, `data_uri_codec`, `deadline_split`, `did_parse`, `email_reply_extract`, `feature_flag_bucket`, `fixed_point_calc`, `gha_workflow_lint`, `graphql_response_check`, `har_summary`, `history_trim_plan`, `hysteresis_control_sim`, `json_coerce_schema`, `json_shrink_for_llm`, `junit_summary`, `jwks_check`, `k8s_manifest_lint`, `lcov_summary`, `llm_refusal_detect`, `lorawan_frame_parse`, `mcu_timer_calc`, `mqtt_packet_parse`, `natural_sort`, `ntp_packet_parse`, `oauth_metadata_check`, `pairwise_preference_stats`, `pareto_front`, `pass_at_k`, `pii_column_classify`, `problem_details_check`, `prompt_prefix_cache_check`, `record_merge_survivorship`, `relative_date_parse`, `rubric_aggregate`, `safe_path_check`, `sarif_summary`, `sbom_summary`, `shell_command_lint`, `sri_hash_calc`, `terraform_plan_summary`, `text_edit_apply`, `vector_store_size_calc`, `web_vitals_grade`, `wifi_channel_plan` | 5 to 7 ($0.005 to $0.007) each; see TOOLS.md for the price of each tool |
| 59 more WORLD WATER tools (live water data: rivers, floods, drought, quality, permits, drinking-water systems, reservoirs, country risk; plus water utility paperwork, lab, procurement and engineering-estimate calculators): `bid_tabulation_water_calc`, `bill_audit_water_calc`, `bill_dispute_letter_build`, `ccr_data_check`, `ccr_section_assemble`, `chain_of_custody_form_build`, `chlorine_dose_calc`, `coagulant_dose_calc`, `conservation_measure_rank_calc`, `conservation_plan_build`, `contract_clause_checklist_water`, `cooling_tower_calc`, `ct_disinfection_calc`, `dmr_data_format_calc`, `equipment_spec_compare_calc`, `et_irrigation_schedule`, `flume_flow_calc`, `hardness_softener_calc`, `holding_time_check_calc`, `incident_report_water_build`, `lab_qc_check_calc`, `lab_test_order_build`, `leak_flow_estimate`, `manning_channel_calc`, `meter_read_validate_calc`, `npsh_check`, `nrw_audit_calc`, `pipe_parallel_split`, `pipe_size_select`, `pump_operating_point`, `pumping_energy_cost`, `rate_structure_compare_calc`, `rational_method_runoff`, `reporting_calendar_build`, `reservoir_mass_balance`, `rfq_water_package_build`, `rights_filing_checklist_build`, `sample_label_sheet_build`, `sampling_cost_forecast_calc`, `sampling_schedule_build`, `saturation_index_calc`, `scs_cn_runoff`, `service_quote_water_build`, `storage_tank_sizing`, `supplier_scorecard_water_calc`, `tank_level_sim`, `tiered_tariff_bill_calc`, `water_compliance_check`, `water_country_risk`, `water_discharge_monitor`, `water_drought_check`, `water_flood_risk`, `water_hammer_surge`, `water_quality_check`, `water_reservoir_status`, `water_search`, `water_unit_convert`, `water_utility_lookup`, `weir_flow_calc` | 5-20 credits each; see TOOLS.md for the price of each tool |
| 34 more allaiforms general tools; allaiforms general tools; allaiforms general tools; grok developer tools; grok developer tools; keyless public-data tools (SEC, Federal Register, USAspending, World Bank, Eurostat, OSV, CISA KEV, package registries, USGS and more); Alfred (safety fix) billing tools; Alfred discovery tools: `apis_guru_lookup`, `bank_of_canada_fx`, `brreg_company_search`, `cfpb_complaint_stats`, `cisa_kev_check`, `cpsc_recalls_search`, `crates_package_info`, `cve_risk_brief`, `deps_dev_package`, `endoflife_date_check`, `eurostat_dataset`, `fdic_bank_lookup`, `federal_register_search`, `fema_disaster_declarations`, `mcp_registry_search`, `nasa_eonet_events`, `nasa_power_climatology`, `nhtsa_recalls_lookup`, `nhtsa_vin_decode`, `noaa_space_weather`, `npm_package_info`, `osv_vuln_check`, `public_holidays_lookup`, `pypi_package_info`, `rdap_domain_lookup`, `registry_package_lookup`, `rest_countries_lookup`, `sec_company_concept`, `sec_company_filings`, `treasury_fiscaldata_query`, `usaspending_award_search`, `usgs_earthquakes_query`, `wikidata_entity_lookup`, `world_bank_indicator` | 5-10 credits each; see TOOLS.md for the price of each tool |
| 0 more grok developer tools; grok water tools; Delist aws_sigv4_sign (HTTP 410, never charged); robots.txt Allow+Sitemap, /.well-known/mcp, /pricing JSON:  | see TOOLS.md each; see TOOLS.md for the price of each tool |
| 0 more Raise 7 x402-below-cost 1-credit tools to 2 credits (A-05):  | see TOOLS.md each; see TOOLS.md for the price of each tool |

Your API key is shown after checkout and emailed to the checkout address. Buying another pack and calling `POST /v1/keys/topup` adds credits to the same key. Check your balance and usage with `GET /v1/keys/me` and `GET /v1/usage`, or the `get_credit_balance` tool. Lost key: https://allai-api.allaihq.workers.dev/keys/recover

Refunds: unused credits are refundable within 30 days of purchase (email ops@allaiforms.com). Spent credits are not refundable. Credits for failed calls are restored automatically. Credits do not expire.

## REST example

```bash
curl -s https://allai-api.allaihq.workers.dev/v1/tools/invoice_quote_pdf \
  -H "Authorization: Bearer ak_live_YOUR_KEY" -H "content-type: application/json" \
  -d '{"kind":"invoice","seller":{"name":"Acme Repair"},"buyer":{"name":"Client Co"},"items":[{"description":"Labor","quantity":2,"unit_price":85}],"tax_rate":8.5}'
```

## Notices

The output is a draft built from the data you supply. It is not legal, tax, medical or financial advice, and the document tools do not certify compliance. You review it and you are responsible for the final documents. ALL AI Forms is a private company, not a government agency or a law firm. Support: ops@allaiforms.com.

## License

MIT, for the contents of this repository. See [LICENSE](LICENSE).
