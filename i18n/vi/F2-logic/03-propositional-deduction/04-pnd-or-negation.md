---
title: Phép tuyển, falsum và phép phủ định
source: content/F2-logic/03-propositional-deduction/04-pnd-or-negation.md
source_hash: "2692bbf8"
translator: agent
reviewed_by: ""
---

## Phép tuyển

Để chứng minh “$A$ hoặc $B$”, chỉ cần chứng minh một trong hai. Để dùng “$A$ hoặc $B$” cho một mục tiêu $C$, ta chứng minh $C$ hai lần: một lần dưới giả thiết $A$, và một lần dưới giả thiết $B$. Đây là [[proof-by-cases|chứng minh chia trường hợp]] của F1. Quy tắc ${\vee}\mathrm{E}$ có ba tiền đề: phép tuyển, một phép suy dẫn của $\chi$ từ trường hợp thứ nhất, và một phép suy dẫn của $\chi$ từ trường hợp thứ hai. Nó rút bỏ hai trường hợp bằng hai nhãn.
$$ \dfrac{\varphi}{\varphi \vee \psi}\ {\vee}\mathrm{I} \qquad \dfrac{\psi}{\varphi \vee \psi}\ {\vee}\mathrm{I} \qquad \dfrac{\varphi \vee \psi \quad \begin{matrix} [\varphi]^{m} \\ \vdots \\ \chi \end{matrix} \quad \begin{matrix} [\psi]^{n} \\ \vdots \\ \chi \end{matrix}}{\chi}\ {\vee}\mathrm{E}^{m, n} $$
Nhãn $m$ chỉ rút bỏ $\varphi$ trong tiền đề thứ hai, và $n$ chỉ rút bỏ $\psi$ trong tiền đề thứ ba. Một giả thiết $\varphi$ trong tiền đề thứ nhất không bị bước này rút bỏ.

::: example ex:pnd-or-cases (Một chứng minh chia trường hợp)
@fig:pnd-or-elim suy dẫn $p$ từ $(p \wedge q) \vee (p \wedge r)$. Trong mỗi trường hợp, ${\wedge}\mathrm{E}$ cho $p$, và ${\vee}\mathrm{E}^{1, 2}$ ghép hai trường hợp lại. Các giả thiết mở là $\{((p \wedge q) \vee (p \wedge r), 0)\}$.
:::

::: figure fig:pnd-or-elim {fig=f2-pnd-or-elim width=0.7}
Một chứng minh chia trường hợp. Phép tuyển đứng bên trái. Mỗi trường hợp có nhánh riêng, với giả thiết và nhãn riêng, và kết thúc bằng cùng công thức $p$. Quy tắc ${\vee}\mathrm{E}^{1, 2}$ rút bỏ $[p \wedge q]^1$ trong nhánh thứ nhất và $[p \wedge r]^2$ trong nhánh thứ hai.
:::

::: example ex:pnd-or-commute (Phép tuyển giao hoán)
$$ \dfrac{p \vee q \quad \dfrac{[p]^1}{q \vee p}\ {\vee}\mathrm{I} \quad \dfrac{[q]^2}{q \vee p}\ {\vee}\mathrm{I}}{q \vee p}\ {\vee}\mathrm{E}^{1, 2} $$
Vậy $p \vee q \vdash q \vee p$. Quy tắc ${\vee}\mathrm{I}$ thứ hai dùng dạng bên trái của quy tắc và quy tắc thứ nhất dùng dạng bên phải.
:::

## Falsum

Công thức $\bot$ sai dưới mọi phép gán, và không quy tắc nào đưa nó vào. Ta đạt tới $\bot$ bằng các quy tắc loại bỏ, thường nhất là bằng ${\to}\mathrm{E}$ từ $\varphi$ và $\varphi \to \bot$. Để dùng $\bot$, ta có thể kết luận một công thức bất kỳ:
$$ \dfrac{\bot}{\varphi}\ {\bot}\mathrm{E} $$
Quy tắc này được gọi là ex falso: từ một mâu thuẫn, mọi thứ đều suy ra được. Nó đúng đắn, vì không phép gán nào làm cho tiền đề đúng.

## Phép phủ định và phép tương đương

Ta đọc $\neg \varphi$ là $\varphi \to \bot$. Khi đó phép phủ định không cần quy tắc mới. Để chứng minh $\neg \varphi$, hãy giả sử $\varphi$ và suy dẫn $\bot$: đây là ${\to}\mathrm{I}$, và một số sách gọi nó là ${\neg}\mathrm{I}$. Từ $\neg \varphi$ và $\varphi$ ta được $\bot$ bằng ${\to}\mathrm{E}$, cũng được gọi là ${\neg}\mathrm{E}$. Cách đọc này khớp với các bảng, vì $\varphi \to \bot$ và $\neg \varphi$ có cùng giá trị dưới mọi phép gán. Tương tự, $\varphi \leftrightarrow \psi$ thay cho $(\varphi \to \psi) \wedge (\psi \to \varphi)$, nên các quy tắc của nó là các quy tắc của $\wedge$ và $\to$.

::: example ex:pnd-negation (Ba phép suy dẫn với phép phủ định)
1. $\vdash \varphi \to \neg \neg \varphi$. Giả sử $[\varphi]^1$ và $[\neg \varphi]^2$; ${\to}\mathrm{E}$ cho $\bot$; ${\to}\mathrm{I}^2$ cho $\neg \neg \varphi$, và ${\to}\mathrm{I}^1$ cho công thức cần tìm.
2. $\neg \varphi \vdash \varphi \to \psi$. Từ $[\varphi]^1$ và $\neg \varphi$ được $\bot$ bằng ${\to}\mathrm{E}$, rồi $\psi$ bằng ${\bot}\mathrm{E}$, rồi $\varphi \to \psi$ bằng ${\to}\mathrm{I}^1$.
3. $\vdash \neg (\varphi \wedge \neg \varphi)$. Từ $[\varphi \wedge \neg \varphi]^1$ được $\varphi$ và $\neg \varphi$ bằng ${\wedge}\mathrm{E}$, rồi $\bot$ bằng ${\to}\mathrm{E}$, rồi công thức cần tìm bằng ${\to}\mathrm{I}^1$.
:::

Phép suy dẫn của @fig:pnd-opening là một phép suy dẫn với phép phủ định thuộc loại này: từ $p \to q$ và $\neg q$ nó suy dẫn ra $\neg p$, bằng giả thiết $p$ và hai bước ${\to}\mathrm{E}$. Đây là một chiều của mệnh đề phản đảo trong F1 (@prop:contrapositive).

::: example ex:pnd-de-morgan-or (Một luật De Morgan)
$\neg (\varphi \vee \psi) \vdash \neg \varphi \wedge \neg \psi$. Với $\neg \varphi$: từ $[\varphi]^1$ được $\varphi \vee \psi$ bằng ${\vee}\mathrm{I}$, rồi $\bot$ cùng với $\neg (\varphi \vee \psi)$ bằng ${\to}\mathrm{E}$, rồi $\neg \varphi$ bằng ${\to}\mathrm{I}^1$. Tương tự ta được $\neg \psi$, và ${\wedge}\mathrm{I}$ ghép chúng lại:
$$ \dfrac{\dfrac{\dfrac{\neg (\varphi \vee \psi) \quad \dfrac{[\varphi]^1}{\varphi \vee \psi}\ {\vee}\mathrm{I}}{\bot}\ {\to}\mathrm{E}}{\neg \varphi}\ {\to}\mathrm{I}^1 \qquad \dfrac{\dfrac{\neg (\varphi \vee \psi) \quad \dfrac{[\psi]^2}{\varphi \vee \psi}\ {\vee}\mathrm{I}}{\bot}\ {\to}\mathrm{E}}{\neg \psi}\ {\to}\mathrm{I}^2}{\neg \varphi \wedge \neg \psi}\ {\wedge}\mathrm{I} $$
Ba luật De Morgan còn lại nằm trong @prop:pnd-de-morgan. Một trong số chúng cần quy tắc của @sec:pnd-classical.
:::

::: check chk:pnd-or-negation
1. Hãy suy dẫn $p \vdash \neg \neg (p \vee q)$.
2. Hãy suy dẫn $\varphi \vee \psi, \neg \varphi \vdash \psi$. Quy tắc nào xử lý trường hợp $\varphi$?
3. Trong ${\vee}\mathrm{E}^{1, 1}$, cả hai trường hợp dùng nhãn 1. @def:pnd-derivation có cho phép điều đó không?
:::
