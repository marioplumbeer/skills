# Imobiliária Gonçalo (boleto by email)

Monthly rent boleto, Brazil. The agency emails it with the PDF attached. Slug: `goncalo`.

## Portal facts

- **Logged-in home**: none. Everything comes from Gmail (Gmail connector), so Chrome and the login and account steps (2, 3, 6) do not apply.
- **No-login routes**: the email. The agency site also offers a 2ª via by CPF or CNPJ; not used, do not type either.

- **Account unit**: the rented house. Folder name: `casa-<number>`, from the payer address on the boleto.

## Find the invoice

1. Search `from:financeiroimob@terra.com.br`. Take the newest **BOLETO ALUGUEL - MÊS DE <month>** from that exact sender. The month is the due month.
2. No Gmail connector: ask the user to download the attachment.
3. If the newest month is older than the current one, say the new boleto has not arrived. If its due date has passed, it may already be paid: the email shows no paid state.

## PDF download

1. `download_gmail_attachment` with the message ID and the attachment name (seen: `Boleto_de_Aluguel_<number>.pdf`). It prints the local path.
2. `cp -n` it to `<target>.pdf`, picking a free name first. Do not use `~/Downloads` diffing (step 7).

Target name: `YYYY-MM.pdf` by due month.

## Check the PDF

It has no text layer (`pdftotext` returns nothing), so read it with OCR (needs poppler and tesseract):

```bash
t=$(mktemp -d) && pdftoppm -r 300 -png -singlefile <target>.pdf "$t/p" && tesseract "$t/p.png" - --psm 6
```

It prints the text and leaves a page image in `$t`, which holds personal data.

1. The beneficiary CNPJ must be `18.401.579/0001-60` (SCF Administração de Imóveis). The sender is a free-mail address, so if it differs or cannot be read, stop, tell the user and do not offer the code.
2. Take the due date and value from the OCR text, then check the barcode line: `echo '<line>' | python3 -I <skill folder>/scripts/check_boleto.py <due, YYYY-MM-DD>`. The amount it prints must match the value.

If OCR or a check fails, open the rendered image and read it; say what was not machine-checked.

## Payment codes

- Barcode line only; no Pix seen. Offer it, and copy it with `pbcopy` only when asked. Never pay.
- When the due date has passed, report the late fee and the "do not accept after 15 days" note.

## Quirks

- The PDF carries the payer's name, CPF and address. Never put them in the repo or repeat them.

## Account problem

- None seen.

## Verified vs not verified

Verified live (Dec 2026): Gmail search, attachment download (one page), OCR of beneficiary, due date, value and barcode line, barcode check. Not verified: a January or later boleto, an unpaid one before its due date, copying the line, paying it.
