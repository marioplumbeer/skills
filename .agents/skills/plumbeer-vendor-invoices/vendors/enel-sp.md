# Enel São Paulo (enel.com.br/pt-saopaulo)

Electricity distributor, São Paulo state, Brazil. Portal language: Portuguese. Slug: `enel-sp`.

## Portal facts

- **Start here**: `https://www.enel.com.br/content/enel-br/pt-saopaulo/login.html` (the **Acesse a Agência Virtual** link on `/pt-saopaulo.html`). It opens the login form. Do not start at a private-area URL: it can spin with no login form.
- **Logged-in home**: `https://www.enel.com.br/pt-saopaulo/private-area/home.html`. Logged in = shows the user's name and "N/M Instalações". Only "Olá" with no name = not usable (see Account problem).
- **Login**: email or celular + password, hCaptcha. User does it. Lockout after 10 failed attempts.
- **Account unit**: *instalação* (installation number, 10 digits).
- **No no-login route** exists on the official site (checked the 2ª via page). Third-party guides describing a CPF-only flow were not found on enel.com.br.

## Accounts

- List: `/pt-saopaulo/private-area/home/installations.html`. Wait 6+ s. The list shows only the first few until you scroll and click **Ver mais**.
- "Active" = status **Ligada**. Others show **Inativa**.
- The same installation number can appear twice, once Ligada and once Inativa. Select the Ligada row.
- The home page defaults to installation "1/M", which is not necessarily the one wanted. Always choose from the list.

## Bills

- Open an installation row, then the **Contas** tab (tabs: Consumo / Contas / Gerenciar).
- Each row: month ("Dez 26"), due date, status, amount, **Ver detalhes**. Link name looks like "Ver detalhe 12/2026 fatura".
- **Statuses seen**: PAGA, PENDENTE, FATURA NEGOCIADA.
- **Download set**: PENDENTE only.
- Older months: **Carregar mais** (not verified).
- The installation page also says "Para essa instalação, você tem N conta(s) ou parcela(s) a pagar" when something is pending.
- "Contas e pagamentos → Pagamento de débitos" lists pending bills only; it is not the history.

## PDF download

- Bill detail page: `/pt-saopaulo/private-area/home/debt-control/bills-analysis.html`.
- Section **Baixar conta em PDF** → button **Baixar PDF**. Find it by ref. **Pagar agora** is nearby and also in a sticky footer; never click it.
- The page POSTs to a `generatepdf` API and returns `application/pdf` (about 0.9 MB observed). Chrome saves it as `enel-boleto.pdf`, or `enel-boleto (N).pdf` if that name exists.
- Pending bill pages also show a Pix copy-and-paste code, QR code and barcode. Offer them; never pay.
- PDF text contains the month (e.g. `12/2026`) and the due date: use it to verify.

## Quirks

- Direct URL navigation can render blank or show "Sua sessão expirou". Wait 5 s, re-read, or click through the menu.
- A narrow window switches to a mobile layout and moves the tabs. Use `find`/`ref`.
- First load after login can spin for several seconds.
- Reject the cookie banner (Reject All).

## Account problem (known failure mode)

After login the home page spins forever; console shows `Cannot read properties of null (reading 'enel_id')` / `'ANLAGE'`; `sessionStorage.alertMergeLogin` says Enel found a duplicate registration and to call **0800-7272-120** for a "unificação de cadastro". Logging in with the other identifier (email vs phone) loaded the account. Tell the user; do not retry logins.

If the home page spins after the user says they logged in, check this before blaming the URL: run `!!sessionStorage.getItem('alertMergeLogin')` with `javascript_tool`. Seen again on 2026-12-29, after a fresh login from the start link.

## Verified vs not verified

Verified live (Dec 2026): login check, Ligada selection, Contas list with statuses, PENDENTE detail page, PDF download to `~/Downloads` with no popup, PDF content (month and due date). Not verified: Carregar mais, custom output folder, installations other than the active ones tested, FATURA NEGOCIADA detail page.
