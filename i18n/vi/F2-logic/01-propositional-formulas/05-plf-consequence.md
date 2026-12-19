---
title: Tính thỏa được và hệ quả
source: content/F2-logic/01-propositional-formulas/05-plf-consequence.md
source_hash: "6604dd9f"
translator: agent
reviewed_by: ""
---

F1 đặt hai câu hỏi về các công thức. Một công thức có đúng ở mọi dòng của bảng của nó không? Một kết luận có đúng ở mỗi dòng mà các tiền đề đúng không? Mục này đặt các câu hỏi đó cho các tập công thức, có thể là tập vô hạn. Hóa ra hai câu hỏi là một câu hỏi, về tính thỏa được.

## Các tập thỏa được

::: definition def:plf-satisfiable (Thỏa được)
Cho $\Gamma$ là một tập công thức. Một phép gán chân trị $v$ *thỏa* $\Gamma$ khi $\overline{v}(\varphi) = 1$ với mỗi $\varphi \in \Gamma$. Tập $\Gamma$ là **thỏa được** khi có một phép gán chân trị thỏa nó, và là không thỏa được nếu ngược lại. Một công thức $\varphi$ là thỏa được khi tập $\{\varphi\}$ là thỏa được.
:::

::: lean def:plf-satisfiable
:::

Tập $\{p \to q, \ q \to r, \ p\}$ là thỏa được, nhờ $p = q = r = 1$. Tập $\{p, \neg p\}$ thì không. Một công thức là không thỏa được đúng khi nó là một mâu thuẫn theo nghĩa của F1, tức sai ở mọi dòng của bảng của nó. Một tập vô hạn có thể không thỏa được trong khi mỗi tập con hữu hạn của nó đều thỏa được không? Chương 4 chứng minh rằng không thể: một tập công thức là thỏa được khi mỗi tập con hữu hạn của nó là thỏa được. Đó là định lý compact của logic mệnh đề.

## Hệ quả

::: definition def:plf-consequence (Hệ quả ngữ nghĩa)
Cho $\Gamma$ là một tập công thức và $\varphi$ là một công thức. Khi đó $\varphi$ là một **hệ quả ngữ nghĩa** của $\Gamma$, viết là $\Gamma \models \varphi$, khi mỗi phép gán chân trị thỏa $\Gamma$ cũng thỏa $\varphi$. Ta viết $\psi_1, \dots, \psi_n \models \varphi$ thay cho $\{\psi_1, \dots, \psi_n\} \models \varphi$, và $\models \varphi$ thay cho $\varnothing \models \varphi$.
:::

::: lean def:plf-consequence
:::

Vì mỗi phép gán đều thỏa $\varnothing$, phát biểu $\models \varphi$ nói rằng mỗi phép gán đều thỏa $\varphi$: vậy $\models \varphi$ nói rằng $\varphi$ là một hằng đúng (@def:tautology). Tương tự, $\varphi \equiv \psi$ đúng khi và chỉ khi $\varphi \models \psi$ và $\psi \models \varphi$, khi và chỉ khi $\models (\varphi \leftrightarrow \psi)$. Ký hiệu $\models$ là một ký hiệu của siêu ngôn ngữ: $\Gamma \models \varphi$ là một phát biểu về $\Gamma$ và $\varphi$, đúng hoặc sai, và nó không phải là một công thức.

::: example ex:plf-consequence (Một chuỗi phép kéo theo)
Cho $\Gamma = \{p \to q, \ q \to r\}$ và $\varphi = p \to r$. Có 8 phép gán cho $p$, $q$, $r$. Hãy viết mỗi phép gán thành xâu các giá trị của $p$, $q$ và $r$, để 101 cho $p$ và $r$ giá trị 1. Các phép gán thỏa $\Gamma$ là 000, 001, 011 và 111. Các phép gán thỏa $\varphi$ là các phép gán có $p = 0$ hoặc $r = 1$: 000, 001, 010, 011, 101 và 111. Tập thứ nhất nằm trong tập thứ hai, nên $\Gamma \models \varphi$. @fig:plf-consequence-sets vẽ hai tập này.
:::

::: figure fig:plf-consequence-sets {fig=f2-plf-consequence-sets width=0.95}
8 phép gán cho $p$, $q$, $r$, mỗi phép gán được viết thành các giá trị của $p$, $q$ và $r$. Vùng trong chứa các phép gán thỏa $\Gamma = \{p \to q, q \to r\}$, và vùng giữa chứa các phép gán thỏa $\varphi = p \to r$. Vùng trong nằm bên trong vùng giữa, và đó chính là nghĩa của $\Gamma \models \varphi$.
:::

Một tập $\Gamma$ lớn hơn có một tập phép gán nhỏ hơn, nên nó có nhiều hệ quả hơn. Nếu $\Gamma$ không thỏa được, tập phép gán của nó là rỗng, và mọi $\varphi$ đều là hệ quả của $\Gamma$.

## Hệ quả và tính không thỏa được

::: proposition prop:plf-consequence-unsat (Hệ quả bằng phản chứng)
$\Gamma \models \varphi$ khi và chỉ khi $\Gamma \cup \{\neg \varphi\}$ không thỏa được.
:::

::: proof
Giả sử $\Gamma \models \varphi$, và cho $v$ thỏa $\Gamma$. Khi đó $\overline{v}(\varphi) = 1$, nên $\overline{v}(\neg \varphi) = 0$, và $v$ không thỏa $\Gamma \cup \{\neg \varphi\}$. Vậy không phép gán nào thỏa tập này.

Ngược lại, giả sử $\Gamma \cup \{\neg \varphi\}$ không thỏa được, và cho $v$ thỏa $\Gamma$. Khi đó $v$ không thỏa $\neg \varphi$, nên $\overline{v}(\neg \varphi) = 0$ và $\overline{v}(\varphi) = 1$. Vậy $\Gamma \models \varphi$.
:::

::: lean prop:plf-consequence-unsat
:::

Đây là phép chứng minh bằng phản chứng của F1, Mục 3.4, dưới dạng một sự kiện về các công thức: để chỉ ra rằng $\varphi$ suy ra từ $\Gamma$, hãy thêm $\neg \varphi$ và chỉ ra rằng không phép gán nào thỏa tất cả chúng. Đặc biệt, $\varphi$ là một hằng đúng đúng khi $\neg \varphi$ không thỏa được. Vậy một chương trình quyết định tính thỏa được cũng quyết định được hệ quả và hằng đúng. Chương 2 dựng một chương trình như thế.

::: proposition prop:plf-semantic-deduction (Diễn dịch ngữ nghĩa)
$\Gamma \cup \{\varphi\} \models \psi$ khi và chỉ khi $\Gamma \models (\varphi \to \psi)$.
:::

::: proof
Giả sử $\Gamma \cup \{\varphi\} \models \psi$, và cho $v$ thỏa $\Gamma$. Nếu $\overline{v}(\varphi) = 0$ thì $\overline{v}(\varphi \to \psi) = 1$. Nếu $\overline{v}(\varphi) = 1$ thì $v$ thỏa $\Gamma \cup \{\varphi\}$, nên $\overline{v}(\psi) = 1$ và lại có $\overline{v}(\varphi \to \psi) = 1$.

Ngược lại, giả sử $\Gamma \models (\varphi \to \psi)$, và cho $v$ thỏa $\Gamma \cup \{\varphi\}$. Khi đó $\overline{v}(\varphi \to \psi) = 1$ và $\overline{v}(\varphi) = 1$, nên $\overline{v}(\psi) = 1$ theo @eq:plf-truth-functions.
:::

::: lean prop:plf-semantic-deduction
:::

Mệnh đề chuyển một giả thiết vào kết luận và ngược lại. Một chứng minh trong F1 cho “nếu $\varphi$ thì $\psi$” đã giả sử $\varphi$ và chứng minh $\psi$; mệnh đề nói rằng phương pháp này đúng đối với các công thức. Chương 3 chứng minh cùng sự kiện này cho các phép suy dẫn, nơi nó là định lý diễn dịch.

## Lập luận hợp lệ

F1 gọi một lập luận với các tiền đề $A_1, \dots, A_n$ và kết luận $B$ là hợp lệ khi $B$ đúng ở mỗi dòng mà mọi tiền đề đều đúng (@def:stmt-valid-argument). Trong ngôn ngữ của chương này, lập luận là hợp lệ đúng khi
$$ A_1, \dots, A_n \models B . $$
Theo @prop:plf-semantic-deduction, áp dụng $n$ lần, điều này đúng khi và chỉ khi $\models A_1 \to (A_2 \to \dots (A_n \to B) \dots)$. Vậy modus ponens là sự kiện $p, \ p \to q \models q$, và chuỗi của @ex:plf-consequence là sự kiện rằng “nếu $p$ thì $q$; nếu $q$ thì $r$; vậy nếu $p$ thì $r$” là một lập luận hợp lệ. Hệ quả tổng quát hơn lập luận hợp lệ ở một điểm: $\Gamma$ có thể là vô hạn. Ta quay lại với các tập vô hạn trong Chương 4.

::: check chk:plf-consequence
1. $\{p \vee q, \ \neg p, \ \neg q\}$ có thỏa được không? Còn $\{p \vee q, \ p \to r, \ q \to r, \ \neg r\}$ thì sao?
2. Hãy quyết định xem $p \vee q, \ \neg p \models q$ có đúng không, và $p \to q \models q \to p$ có đúng không. Với khẳng định sai, hãy đưa ra một phép gán cho thấy điều đó.
3. Hãy dùng @prop:plf-consequence-unsat để chỉ ra rằng $\models p \vee \neg p$.
:::
