# Health insurance (Amil, boleto by email)

Monthly health plan boleto, Brazil. Amil emails it with the PDF attached. Slug: `health-insurance`.

## Portal facts

- **Logged-in home**: none. Everything comes from Gmail (Gmail connector), so Chrome and the login and account steps (2, 3, 6) do not apply.
- **Login**: none.
- **Account unit**: the contract. Folder name: the **Contrato** number from the email.
- **No-login routes**: the email. Amil's site and app also have the boleto; not used.

## Find the invoice

1. Search `from:amil.efaturamento@amil.com.br`. Take the newest **Seu boleto digital Amil** message with that exact sender (ignore the user's own forwards).
2. Read it with `get_thread` (plain text). It gives the month, **data de vencimento**, **Contrato**, the barcode line and the Pix code.
3. No Gmail connector: ask the user to download the attachment.
4. A newest boleto whose due date has passed may already be paid. The email shows no paid state: say so.

## PDF download

1. `download_gmail_attachment` with the message ID and the attachment name (seen: `Boleto_eFaturamento_<date time>.pdf`, listed as `text/plain` but it is a PDF). It saves a local file and prints its path.
2. `cp -n` it to `<target>.pdf`, picking a free name first. Do not use `~/Downloads` diffing (step 7).
3. Verify with `file` (PDF) and size > 0.
4. The PDF is password-protected. After the barcode check below, run `swift <skill folder>/scripts/check_pdf.swift <target>.pdf 50749 <due DD/MM/YYYY> <amount 1.234,56>` (macOS only). `pdftotext` rejects this password, so do not use it here.

Target name: `YYYY-MM.pdf` by due month.

**Password**: `50749` (first 5 digits of the holder's CNPJ). The owner chose to store these digits here. Store no other digits of it. Keep the file protected, and tell the user this password when reporting.

## Payment codes

1. Check the barcode line, which also gives the amount: `echo <47 digits> | python3 -I <skill folder>/scripts/check_boleto.py <due, YYYY-MM-DD>`.
2. The Pix code has no amount inside. Check it, and copy it only if it passes:

```bash
code='<Pix code exactly as in the email>'
printf %s "$code" | python3 -I <skill folder>/scripts/check_pix.py --dynamic && printf %s "$code" | pbcopy
```

3. Say the code is on the clipboard; do not print it. Ask the user to check beneficiary and amount in the bank app. On FAIL, copy nothing and say so.
4. If the due date has passed, or the clipboard holds another unpaid vendor's code, ask before copying.

## Quirks

- The email carries the company name, part of its CNPJ and the contract number. Never put them in the repo.
- Links in the email are trackers. None is needed.

## Account problem

- None seen.

## Verified vs not verified

Verified live (Dec 2026): Gmail search, reading the email, attachment download (a one-page protected PDF), opening it with the password (due date, amount and barcode found), barcode check digits, amount and due date, Pix CRC check. Not verified: copying the Pix code to the clipboard, pasting it into a bank app, an email for a paid month.
