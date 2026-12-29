# Agenda Edu (web.agendaedu.com)

School tuition and after-school fees, Brazil, portal language Portuguese. Agenda Edu portal; the bills are an embedded Sisalu module (sisalu.com.br). Slug: `agenda-edu`.

## Portal facts

- **Logged-in home**: `https://web.agendaedu.com/`. After login it may ask **Selecione seu perfil**: pick the **Responsável** profile. Logged in = **Resumo** cards and the **Meus aplicativos** section.
- **Login**: same URL (email or username + password, Cloudflare check, or Google / Microsoft / Apple). The user does it. Lockout rules unknown.
- **Account unit**: the student (**Aluno** selector).
- **No-login routes**: not checked.

## Accounts

- Home → **Meus aplicativos** → **Boletos de Mensalidade** (URL ends `/responsibles/dynamic_modules/boletos-sisalu`).
- **Aluno** lists the students, **Ano Letivo** the school year. Handle each student.
- Folder name: `<student first name, lowercase>`.

## Bills

- The list is a cross-origin iframe: `find`, `read_page` and page JavaScript cannot see it. Use screenshots; clicking by coordinate is the only option here (an exception to step 6). The rows have no pay button.
- Change year: scroll to the top, click the **Ano Letivo** box, type the year and Enter, wait 6 s. Screenshot to confirm it changed.
- Each card: title (`<type> - <Mon> / <year>`), Mês/Ano, Descrição, Vencimento, Valor, Situação, Valor pago, Boleto.
- **Types seen**: Mensalidade, Período + alimentação, Matrícula. One month can have several.
- **Statuses seen**: Pago, A Pagar, Atrasado.
- **Download set**: A Pagar or Atrasado with a **Ver Boleto** link. A row showing `-` has no boleto: report it as unpaid and not downloadable.
- A banner **Existem parcelas atrasadas em outros anos** means overdue rows exist elsewhere. Check the other years and always tell the user.
- A school year can include rows from the previous calendar year (Matrícula).

## PDF download

There is no PDF button. **Ver Boleto** opens an HTML boleto in a new tab (`sisalu.com.br/api/tutorweb/boleto/ver?...`).

1. In that tab, save the rendered page with `javascript_tool`:

```js
const c = document.documentElement.cloneNode(true);
c.querySelectorAll('script').forEach(s => s.remove());
const b = document.createElement('base');
b.href = location.origin + location.pathname;
c.querySelector('head').prepend(b);
const a = document.createElement('a');
a.href = URL.createObjectURL(new Blob(['<!DOCTYPE html>\n' + c.outerHTML], { type: 'text/html' }));
a.download = 'agenda-edu-boleto.html';
document.body.appendChild(a); a.click(); a.remove();
```

2. Move the new file from `~/Downloads` into an empty temp folder.
3. `mkdir -p` the target folder (the script does not create it), then run `swift <skill folder>/scripts/html2pdf.swift <temp>/agenda-edu-boleto.html <target>.pdf https://sisalu.com.br/api/tutorweb/boleto/ver` (macOS only; it never overwrites).
4. Delete the temp HTML (it holds personal data) and close the boleto tab.

- Target name: `YYYY-MM-<type>.pdf` (due month; type = `mensalidade`, `periodo-alimentacao`, `matricula`), then `_2` if taken.
- Payment codes: barcode and typeable line on the boleto. No Pix seen. Offer only; never pay.
- Verify with `pdftotext`: due date, value, and the month named in **Instruções**. Look at every rendered PDF to confirm the barcode is there: a failed image still exits 0.
- The boleto may show a discounted total until the due date: report both values.

## Email fallback (not verified in this skill)

Use only if the portal route fails, or the user asks for the emailed bill. Needs the Gmail connector; if the sender is unknown, ask the user.

- A school may email each bill type separately (tuition and after-school in two messages), with a short `sisalu.com.br/u/...` link and the typeable line.
- The linked page has no PDF button. An earlier run noted that Chrome headless `--print-to-pdf` saved it; if that yields no file, stop and say so.
- Treat the link like the boleto URL in Quirks: it may expose the payer's data. Check the PDF as in "PDF download".

## Quirks

- The boleto tab URL carries the payer's personal data. Never repeat, log, edit or re-open it by hand.
- `Chrome --headless --print-to-pdf` produced no file when tried; use the script.

## Account problem

- None seen.

## Verified vs not verified

Verified live (Dec 2026): profile selection, Boletos de Mensalidade, year switching, the three statuses, one **A Pagar** Mensalidade from Ver Boleto to PDF with text and barcode checked. Not verified: more than one student or school profile, an Atrasado boleto (those seen had no link), a Período + alimentação or Matrícula boleto, custom output folder, expired session, the email fallback (from an earlier session note, never run through this skill).
