# Honda Serviços Financeiros (hondaservicosfinanceiros.com.br)

Vehicle financing (BHB financing contract seen), Brazil. Portal language: Portuguese. Slug: `honda`.

## Portal facts

- **Entry**: `https://www.hondaservicosfinanceiros.com.br/clientes/bhb-boleto/2via`. Logged out it redirects to `/clientes/login`.
- **Login**: `/clientes/login`, **CPF + password**, reCAPTCHA badge. The user does it. Do not retry logins.
- **After login**: `/clientes/listagem-de-servicos-contratados`, tabs Todos / Consórcio / Financiamentos / Seguros.
- **Account unit**: *contrato* (contract number, 7 digits). Other contract types (Consórcio, Seguros) exist as tabs; only Financiamentos was seen.
- **No-login route**: none seen.

## Accounts

- Financiamentos table: contract number, bem (vehicle), prazo, status ("Em Andamento").
- "Active" = status **Em Andamento**.
- To open one: select its radio, click **Continuar** → `/clientes/visualizar-contrato/bhb`. The contract page shows its number; "Alterar proposta" switches contract.

## Bills

- There is **no bill history and no paid/pending status**. The portal exposes only the **current installment** ("Parcela Vigente": parcel number, due date, total).
- Allowed only for customers up to date or **up to 10 days past due**; otherwise the portal refuses (not verified what it shows).
- **Download set**: the current installment, always (it is by definition unpaid).
- File month = **due-date month** (due 24/12/2026 → `2026-12.pdf`).
- Older documents may be under **Extrato** or **Documentos** (not explored).

## PDF download

1. Contract page → **Boleto Eletrônico** (button) → `/clientes/bhb-boleto`.
2. Options: **2ª via de Boleto**, Boleto de Quitação (payoff), Antecipação de Parcelas (prepay), Boleto Digital. Use only **2ª via de Boleto** (`/clientes/bhb-boleto/2via`). Never click the other three.
3. Click **Gerar 2ª Via**. A modal opens: boleto value, the boleto code (linha digitável) and three icon buttons: copy, **download ("Baixar PDF")** and print.
4. Click the download button by ref (accessible name "Baixar PDF"). Not print, not copy.
5. Chrome saves `boleto-2via-bhb-<timestamp>.pdf` to `~/Downloads` with no popup. Observed: 1 page, PDF 1.4, about 8.7 KB.
6. Verify with `pdftotext`: it contains the due date (`Vencimento`), the total, and the same linha digitável as the modal.
- Offer the linha digitável (copy code) in the report; never pay.

## Quirks

- The page text does not show the modal content reliably; read it with a screenshot.
- "Gerar 2ª Via" generates a boleto on Honda's side; click once per run.
- Use `find`/`ref`; the modal icons have no visible labels.

## Account problem

None seen.

## Verified vs not verified

Verified live (Dec 2026): login redirect, contract list, contract page, 2ª via flow, modal, PDF download to `~/Downloads` with no popup, PDF content (due date, total, linha digitável). Not verified: more than one contract, Consórcio/Seguros contracts, behaviour more than 10 days past due, Extrato/Documentos history, side effects of repeated "Gerar 2ª Via".
