---
name: plumbeer-vendor-invoices
description: Download unpaid vendor invoices as PDFs from a vendor's customer portal or email (electricity, vehicle financing, school tuition, rent, health insurance) and file them on disk as <vendor>/<account>/YYYY-MM.pdf. Use whenever the user wants to pull, fetch, grab, download or save a bill, invoice, fatura, "conta de luz", boleto, parcela, mensalidade, rent ("aluguel"), health plan ("plano de saúde") or "2ª via" from a named vendor, even without saying "skill" or naming the portal. Supported now: Enel SP, Honda Serviços Financeiros, Santander Financiamentos, Agenda Edu (school tuition), Imobiliárias Pinotti and Gonçalo (rent), Amil (health insurance); any other vendor goes through "Adding a vendor", never improvised. Drives the user's Chrome (the user logs in), defaults to active accounts and unpaid bills, and never pays, prepays or changes account state.
license: MIT
compatibility: >-
  Requires Claude in Chrome (the mcp__claude-in-chrome__* tools) with the user already
  logged in to the vendor portal; the built-in browser pane is not supported.
  agenda-edu, pinotti and amil also need macOS with swift; pinotti, goncalo and amil need the Gmail connector (goncalo and amil need no Chrome); goncalo also needs poppler and tesseract. Uses
  pdftotext (poppler) for content checks when it is installed.
metadata:
  author: plumbeer
  version: "2.0"
---

# Vendor invoices

One procedure, one file per vendor. The procedure below is vendor-neutral; everything portal-specific (URLs, labels, statuses, quirks) lives in `vendors/<vendor>.md`.

## Supported vendors

| Vendor | Category | File | Status |
|---|---|---|---|
| Enel São Paulo | Electricity | [vendors/enel-sp.md](vendors/enel-sp.md) | Validated live end to end |
| Honda Serviços Financeiros | Vehicle financing | [vendors/honda.md](vendors/honda.md) | Validated live end to end |
| Santander Financiamentos | Vehicle financing | [vendors/santander.md](vendors/santander.md) | Carnê (parcels after the current one) validated; current parcel not obtainable via the portal (Gerar boleto failed), see file |
| Agenda Edu | School | [vendors/agenda-edu.md](vendors/agenda-edu.md) | One unpaid Mensalidade boleto validated; see file for the rest |
| Imobiliária Pinotti | Rent | [vendors/pinotti.md](vendors/pinotti.md) | One unpaid invoice validated: receipt PDF and Pix code |
| Imobiliária Gonçalo | Rent | [vendors/goncalo.md](vendors/goncalo.md) | Attached boleto validated on a past-due month |
| Amil | Health insurance | [vendors/amil.md](vendors/amil.md) | Attachment, PDF content and code checks validated |

All vendors are in Brazil. A request by category ("aluguel", "escola", "plano de saúde") means every vendor in that category: fetch each and report them separately.

Not in the table? Follow "Adding a vendor" at the bottom. Do not improvise a download for an unlisted vendor.

## Inputs

- **Vendor**: required. Match it to a file above; if ambiguous, ask.
- **Account(s)**: optional (installation, contract, customer number). Default: every account the vendor file defines as active. Never rely on the portal's default account.
- **Output folder**: default `~/Downloads/plumbeer-vendor-invoices/`. Files go to `<folder>/<vendor>/<account>/YYYY-MM.pdf` (month = due-date month). If one PDF holds several bills, name it by its real range, as the vendor file says; a vendor with several bill types per month may add a type suffix. Offer a custom folder in the plan.
- **Scope**: default unpaid only (statuses the vendor file marks as "download"). Paid or negotiated bills only when the user asks by name.

## Only what was asked

This skill gets documents. It acts only on a request to fetch, download or save an invoice. If the user asks to pay, prepay, negotiate, pay off, change the payment method or anything else that changes state, do not start the procedure: say you cannot do that, say you can fetch the PDF or show the payment code so they can pay themselves, and wait for their answer. The standing permission in step 5 is for the fetch they asked for, not for a fetch they did not ask for.

## Use Chrome, not the built-in browser

Use Claude in Chrome (`mcp__claude-in-chrome__*`); load its tools in one ToolSearch call. Its downloads land in `~/Downloads` without a popup (validated for every vendor above). Built-in pane saving was inconsistent.

## Procedure

1. **Read the vendor file** first. Use its URLs, labels and quirks, not memory.
2. **Login check.** Open the vendor's logged-in page in a new tab and read it. If it shows a login page or an empty/spinning state, stop and ask the user to log in themselves in that tab. Never type credentials, solve a captcha, sign out, or create accounts. Reject non-essential cookies on banners.
3. **List accounts** and keep the active ones (or the ones the user named). Match by the vendor's status label, not by number alone when numbers can repeat.
4. **Read each account's bill list** and keep bills whose status is in the vendor's "download" set.
5. **Plan, then go.** Downloading and generating invoice PDFs or boletos is pre-authorized by the user (standing permission): do not ask "Proceed?". Show a short table first (vendor, account, month, due date, amount, target path, file count) so the user can interrupt, then download. This permission covers only getting the document. It never covers paying, prepaying (antecipar), negotiating, paying off (quitar), changing payment method or any other state change: for those, stop and tell the user.
6. **Download.** Open each bill, locate the PDF button with `find`, click by `ref`, never by screen position (pay buttons are often adjacent). The one exception to avoiding pay-labelled buttons is a control a vendor file shows to only reveal a payment code. A vendor file may define another route (no PDF button, or content `find` cannot reach); follow it. Click once per bill; some portals regenerate the PDF on every click.
7. **Verify and file.** Snapshot `ls ~/Downloads` before and diff after ~10 s. Check `file` says PDF and size > 0; confirm the month or due date appears in the text if `pdftotext` exists. `mkdir -p` the target, then move the one new file with `mv -n`. `mv -n` skips silently when the name is taken, so pick a free name first (`YYYY-MM.pdf`, else `YYYY-MM_2.pdf`, never overwrite), and afterwards confirm the final path exists and `file` says PDF and the new file is gone from `~/Downloads`. No new file, or any check failing: say so; never claim success.
8. **Report** per file: path, month, amount, due date. If the portal shows a payment code (Pix, barcode), say it is available and show it only when the user asks; never pay. A vendor file may copy the code to the clipboard as part of the fetch.

## Guardrails (all vendors)

- Never pay, negotiate, change settings or click anything that changes account state.
- Never delete or overwrite other files in `~/Downloads`.
- Never put personal data (names, addresses, document numbers, account numbers) in skill files; keep those in the run, not the repo. One exception, chosen by the owner: a PDF open password written in its vendor file.
- Login lockouts exist: do not retry logins; tell the user.
- Vendor files must say what was verified live and what was not.

## Adding a vendor

1. Copy [vendors/_template.md](vendors/_template.md) to `vendors/<vendor-slug>.md`.
2. With the user logged in, walk the real portal in Chrome and fill the template from what you see. Record the exact labels and URLs.
3. Validate end to end on a real unpaid bill: download, `file` check, content check. Downloading is covered by the standing permission in step 5; if the only route to the bill is a flow that pays, prepays or changes state, stop and ask.
4. Mark each step verified or not verified, add the vendor to the table above, and tell the user.
