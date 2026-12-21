# Santander Financiamentos (santanderfinanciamentos.com.br)

Vehicle financing, Brazil. Portal language: Portuguese. Slug: `santander`.

## Portal facts

- **Entry**: `https://www.santanderfinanciamentos.com.br/spa-mktfinweb/` (Angular SPA, hash routes). Dismiss the "Atalho para o Portal do Cliente" popup with "Ok, entendi".
- **Login paths**: "Já sou correntista Santander", **"Não sou correntista Santander"**, and a PJ route. The user's account is non-correntista.
- **Login**: non-correntista redirects to `login.santander.com.br` (CPF + portal password). The user does it. First access ("Primeiro acesso? Entre por aqui") is sign-up: never use it.
- **Home**: `#/home`. A marketing ad popup may appear; close it with its X.
- **Account unit**: *contrato* (financing contract). The contract number was not captured; the home card shows vehicle, status, parcel and due date.
- **No-login route**: not found. The "2º via de boletos" menu link on the login page did not navigate.

## Accounts

- Home shows one card per contract: status ("Em dia"), vehicle, "Parcela 0/36", amount, "Vencimento em", **Pagar parcela**, **Acessar contrato**.
- "Active" = status "Em dia" (not verified what other statuses look like).
- Only one contract was seen. Multiple contracts not verified (card carousel?).

## Bills

- Menu **Principais Serviços** (click to open) → groups: Boletos (Antecipar ou 2ª via de boleto, Quitar contrato, Emitir carnê), Contrato e Declaração (Cópia de contrato, Comprovante de pagamento, Detalhes do contrato, Declaração de IR, Descritivo de crédito, Status de solicitações), Conta, Financiamento.
- **Antecipar ou 2ª via de boleto** → `#/contrato/parcelas`: tabs Parcelas abertas / Parcelas pagas, one row per parcel (number, due date, discount, amount), checkboxes, and the button **Antecipar parcela**. This is the **prepayment** flow (parcel 01 comes pre-ticked with a discount). Never click Antecipar parcela.
- **Download set**: whatever the carnê contains (see below). Paid history lives under Parcelas pagas / Comprovante de pagamento (not explored).

## PDF download (carnê)

1. From any logged-in page: **Principais Serviços → Boletos → Emitir carnê**. A "Carnê" modal opens with a preview and **Salvar em PDF**.
2. Click **Salvar em PDF** by ref (it is a generic element, not a button role). Chrome saves `Carne.pdf` to `~/Downloads` with no popup.
3. Observed: 18 pages, ~139 KB, **35 boletos: parcels 02/36 to 36/36** of a 36-parcel contract (monthly due dates), two per page. **Parcel 01 is not in the carnê.** The modal preview shows only the first few parcels; read the PDF, not the modal.
4. Verify with `pdftotext`: lines `PARCELA/PLANO NN/36`, `VENCIMENTO dd/mm/yyyy`, amounts. Name the file by its real range (for example `carne_parcelas-02-a-36.pdf`), never by what the preview showed.

## Gap: the next parcel

The nearest unpaid parcel (01/36) is not in the carnê.

Explored (Dec 2026), no boleto found for it without the prepayment flow:
- **Acessar contrato** (home card) → `#/contrato/detalhes`: contract number, financed amount, installment, rates, **Forma de pagamento: Boleto**, service tiles (the same menu items), and **Mostrar parcelas**.
- **Mostrar parcelas** → `#/contrato/parcelas`: the same parcel list as "Antecipar ou 2ª via de boleto". Parcel 01 is pre-ticked, tagged "Antecipação", with a discounted final value (lower than the parcel amount). The only action there is **Antecipar parcela**.
- So the portal's only visible way to a boleto for parcel 01 is **Antecipar parcela**. It builds a prepayment boleto at the discounted value, not the plain parcel bill. Its next screen was **not opened** (prepaying is outside the standing download permission).
- Not explored: the home card's **Pagar parcela**.

**Antecipar parcela screen** (opened, nothing generated): "Detalhes do boleto" with a **Vencimento do boleto** date field (allowed range: today to the parcel's real due date), the value, and **Gerar boleto**. The default date is today and shows the discounted value. Typing the parcel's real due date into the field changes the value to the plain parcel amount, **no discount**. So a boleto for the plain bill = Antecipar parcela → set the due date to the parcel's real due date → Gerar boleto. What happens after Gerar boleto (PDF, modal, download button) is **not verified**.

Rule: do not click Antecipar parcela or Pagar parcela on your own. If the user needs parcel 01, tell them it is not in the carnê, name the Antecipar route and the discount, and ask.

The contract number is shown under Detalhes do contrato (`#/contrato/detalhes`); use it as the `<account>` folder name. It also appears as the boleto "nosso número"/document number. Do not write it into skill files.

## Quirks

- Hash-route SPA: `get_page_text` returns the whole page even with the modal open; extract the modal's parcels with JS if needed.
- The Principais Serviços menu must be clicked open; menu links in the DOM do nothing while it is closed.
- Ads and shortcut popups appear on load.

## Account problem

None seen.

## Verified vs not verified

Verified live (Dec 2026): non-correntista login redirect, home card, Principais Serviços menu, parcel list page, Emitir carnê modal, PDF save to `~/Downloads` with no popup, PDF content (parcels 02 to 36). Not verified: parcel 01 / Pagar parcela, Parcelas pagas, Comprovante de pagamento, multiple contracts, correntista login, the contract number.
