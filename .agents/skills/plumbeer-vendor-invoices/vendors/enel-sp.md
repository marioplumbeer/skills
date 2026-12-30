# Enel São Paulo (enel.com.br/pt-saopaulo)

Electricity distributor, São Paulo state, Brazil. Portal language: Portuguese. Slug: `enel-sp`.

## Portal facts

- **Start here**: `https://www.enel.com.br/content/enel-br/pt-saopaulo/login.html` (the **Acesse a Agência Virtual** link on `/pt-saopaulo.html`). It opens the login form. Do not start at a private-area URL: it can spin with no login form. Have the user log in **in the tab you will read**.
- **Logged-in home**: `https://www.enel.com.br/pt-saopaulo/private-area/home.html`. Logged in = shows the user's name and "N/M Instalações". Only "Olá" with no name = not usable (see Login and spinner problems).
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

## Login and spinner problems

**Login rejected** ("Falha ao entrar", URL has `errorCode=17002`): wrong email or password. A saved password can be stale. Ask the user to reset it (**Recupere a senha**); do not retry. The popup also suggests an unconfirmed registration. Seen 2026-12-30: a password reset fixed it. `17003` means locked account in [WSO2's error codes](https://is.docs.wso2.com/en/next/references/troubleshoot/error-codes/) (not seen here; that Enel runs WSO2 is inferred from the login parameters).

**Home page spins** with only "Olá", console shows `Cannot read properties of null (reading 'enel_id')` / `'ANLAGE'`:

1. Run `!!sessionStorage.getItem('currentUser')` with `javascript_tool`. The home page reads the account from it, and `sessionStorage` belongs to one tab. The header can show **Perfil** while it is missing.
2. If `false`: open the **Start here** URL in that tab, ask the user to log in there, then check again. Seen 2026-12-30: after that the account loaded, and URL navigation in the same tab kept working.
3. If `true` and it still spins: not diagnosed. Tell the user; Enel's line is **0800-7272-120**.

`sessionStorage.alertMergeLogin` ("duplicate registration, ask for unificação de cadastro") is **not** evidence of an account problem: the site's script appears to store it from page content, and it was present on an account that then loaded normally.

## Verified vs not verified

Verified live (Dec 2026): login check, Ligada selection, Contas list with statuses, PENDENTE detail page, PDF download to `~/Downloads` with no popup, PDF content (month and due date). Also verified 2026-12-30: rejected login (17002), spinner without `currentUser`. Not verified: whether a new tab gets `currentUser` from a login made in another tab, Carregar mais, custom output folder, installations other than the active ones tested, FATURA NEGOCIADA detail page.
