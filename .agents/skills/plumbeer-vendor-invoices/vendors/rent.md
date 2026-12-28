# Rent (Imobiliária Pinotti, billed through Superlógica)

Monthly rent with condo fee, taxes and utilities, Brazil, portal language Portuguese. The invoice arrives by email and links to a public Superlógica page. Slug: `rent`.

## Portal facts

- **Logged-in home**: none. The email link opens the invoice directly (tokenized URL), so step 2 (login check) and step 3 (list accounts) do not apply.
- **Login**: none.
- **Account unit**: the rented unit. Folder name: `apto-<number>`, read from the invoice's **Endereço**.
- **No-login routes**: the email link is the route.

## Find the invoice

1. Search Gmail (Gmail connector) for `from:imobiliaria@pinotti.com.br (subject:"vence hoje" OR subject:"vencerá daqui")`. Take the newest. Other Pinotti mail (adjustment notices, greetings) is not an invoice.
2. No Gmail connector: ask the user to paste the link.
3. The body gives **Emissão**, **Vencimento** and **Valor**, and the button **Ver cobrança atualizada**. The link is in the HTML body (`messageFormat: FULL_CONTENT`).
4. Open it in Chrome only if the sender is exactly `imobiliaria@pinotti.com.br` and the URL starts with `https://adm053012.superlogica.net/clients/areadocliente/publico/cobranca/`. Anything else: stop and tell the user.
5. A newest invoice whose due date has passed may already be paid. The page was not seen in a paid state, so ask before going on.

## Bills

- One invoice per email: **Nº do boleto**, **Valor atualizado**, **Vencimento**, **Competência**, and **Resumo da fatura** (the receipt).
- **Valor atualizado** is the amount to use. If it differs from the email's **Valor**, report both.

## Receipt PDF

There is no PDF button. Do this **before** clicking Pagar, so the PDF holds only the receipt.

1. On the freshly loaded page, run with `javascript_tool`:

```js
const c = document.documentElement.cloneNode(true);
c.querySelectorAll('script, iframe, input, textarea, .cc-window, .pagarBoleto').forEach(e => e.remove());
const b = document.createElement('base');
b.href = location.origin + '/';
c.querySelector('head').prepend(b);
const a = document.createElement('a');
a.href = URL.createObjectURL(new Blob(['<!DOCTYPE html>\n' + c.outerHTML], { type: 'text/html' }));
a.download = 'rent-fatura.html';
document.body.appendChild(a); a.click(); a.remove();
```

2. Move the new file from `~/Downloads` into an empty temp folder.
3. `swift <skill folder>/scripts/html2pdf.swift <temp>/rent-fatura.html <target>.pdf https://adm053012.superlogica.net/` (macOS only; it never overwrites).
4. Delete the temp HTML (it holds personal data).
5. Verify with `pdftotext`: due date, value and **Resumo da fatura**.

Target name: `YYYY-MM.pdf` by due month (the competência is the month before).

## Pix code

Part of the default fetch for this vendor: the user wants it on the clipboard.

1. `find` **Pagar** and click it by `ref`. Here it only opens **Forma de pagamento** on the same page. No money moves.
2. In that panel keep **No Pix** (preselected when seen), not **No boleto bancário**.
3. `find` **Copiar código Pix** and click it by `ref`. It overwrites the clipboard.
4. An **Importante** dialog asks to check beneficiary, bank and amount. Click **OK**.
5. Check the clipboard: `pbpaste | python3 -I <skill folder>/scripts/check_pix.py <valor, e.g. 1234.56>`. On FAIL, say so and do not claim it was copied.
6. Report that the code is on the clipboard, and repeat the dialog's advice. Do not print the code. The user pastes it into their bank app and pays.

## Quirks

- The URL carries the payer's email and a token. Never repeat it, log it or write it to a file.
- A cookie banner covers the bottom. Its only button (**Prosseguir**) accepts the policy: leave it, clicking by `ref` works under it.
- Screenshots can show the top of the page after clicking Pagar; `scroll_to` **No Pix**.
- The page also offers **Imprimir** and a boleto option. Neither was used.

## Account problem

- None seen.

## Verified vs not verified

Verified live (Dec 2026): Gmail search, opening the link without login, receipt HTML to PDF (text and layout checked), Pagar, No Pix, Copiar código Pix, clipboard CRC and amount check. Not verified: a paid or overdue invoice, an expired link, the boleto option, pasting the code into a bank app.
