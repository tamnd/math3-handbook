---
title: Tập phi mâu thuẫn
source: content/F2-logic/04-propositional-completeness/02-psc-consistent.md
source_hash: "1bb23db3"
translator: agent
reviewed_by: ""
---

Tính đầy đủ nói: nếu $\Gamma \models \varphi$ thì $\Gamma \vdash \varphi$. Ta chứng minh mệnh đề phản đảo. Nếu $\Gamma \nvdash \varphi$, ta phải tìm một phép gán thỏa $\Gamma$ nhưng không thỏa $\varphi$, tức là một phép gán thỏa $\Gamma \cup \{\neg \varphi\}$. Mục này biến giả thiết $\Gamma \nvdash \varphi$ thành một tính chất của tập $\Gamma \cup \{\neg \varphi\}$, tính chất phi mâu thuẫn.

## Tính phi mâu thuẫn

::: definition def:psc-consistent (Tập phi mâu thuẫn)
Một **tập phi mâu thuẫn** các công thức là một tập $\Gamma$ với $\Gamma \nvdash \bot$. Một tập $\Gamma$ với $\Gamma \vdash \bot$ là mâu thuẫn.
:::

::: lean def:psc-consistent
:::

Tính phi mâu thuẫn là một tính chất của các phép suy dẫn, còn tính thỏa được (@def:plf-satisfiable) là một tính chất của các phép gán. Tập $\{p, p \to q, \neg q\}$ là mâu thuẫn: ${\to}\mathrm{E}$ cho $q$ từ hai công thức đầu, và ${\to}\mathrm{E}$ với $\neg q = q \to \bot$ cho $\bot$. Tập rỗng là phi mâu thuẫn, vì $\bot$ có giá trị $0$ dưới mỗi phép gán và tính đúng đắn cho $\nvdash \bot$. Mệnh đề tiếp theo gom các sự kiện nối tính phi mâu thuẫn với tính suy dẫn được.

::: proposition prop:psc-consistent-iff (Tính phi mâu thuẫn và tính suy dẫn được)
Với mỗi tập công thức $\Gamma$ và mỗi công thức $\varphi$:

1. $\Gamma$ là mâu thuẫn khi và chỉ khi $\Gamma \vdash \psi$ với mỗi công thức $\psi$;
2. $\Gamma \nvdash \varphi$ khi và chỉ khi $\Gamma \cup \{\neg \varphi\}$ là phi mâu thuẫn;
3. $\Gamma \cup \{\varphi\}$ là mâu thuẫn khi và chỉ khi $\Gamma \vdash \neg \varphi$;
4. $\Gamma$ là phi mâu thuẫn khi và chỉ khi mỗi tập con hữu hạn của $\Gamma$ là phi mâu thuẫn.
:::

::: proof
1. Nếu $\Gamma \vdash \bot$ thì ${\bot}\mathrm{E}$ cho $\Gamma \vdash \psi$ với mỗi $\psi$. Chiều ngược lại là trường hợp $\psi = \bot$.
2. Giả sử $\Gamma \cup \{\neg \varphi\} \vdash \bot$. Gán cho các lá mở $\neg \varphi$ một nhãn mới $n$, như trong chứng minh của @prop:pnd-move-assumption, và áp dụng $\mathrm{RAA}^n$: điều này cho $\Gamma \vdash \varphi$. Ngược lại, cho $\Gamma \vdash \varphi$. Từ một phép suy dẫn của $\varphi$ và lá $\neg \varphi$, tức là $\varphi \to \bot$, quy tắc ${\to}\mathrm{E}$ cho $\bot$. Vậy $\Gamma \cup \{\neg \varphi\} \vdash \bot$.
3. Theo @prop:pnd-move-assumption, $\Gamma \cup \{\varphi\} \vdash \bot$ khi và chỉ khi $\Gamma \vdash \varphi \to \bot$, và $\varphi \to \bot$ chính là $\neg \varphi$.
4. Nếu $\Gamma \vdash \bot$ thì $\Gamma_0 \vdash \bot$ với một $\Gamma_0 \subseteq \Gamma$ hữu hạn, theo @prop:pnd-finite-assumptions. Ngược lại, nếu một tập con hữu hạn suy dẫn được $\bot$ thì $\Gamma$ cũng vậy, theo phép làm yếu (@prop:pnd-weakening).
:::

::: lean prop:psc-consistent-iff
:::

Phần 2 là chỗ duy nhất trong chứng minh tính đầy đủ mà quy tắc RAA tham gia. Nó là dạng hình thức của chứng minh bằng phản chứng: để suy dẫn $\varphi$, hãy chỉ ra rằng $\neg \varphi$ dẫn tới $\bot$. Không có RAA, phần 2 không còn đúng, và tính đầy đủ với các giá trị $0$ và $1$ cũng vậy. Theo @prop:psc-peirce-not-intuitionistic, hằng đúng $p \vee \neg p$ không có phép suy dẫn trực giác nào.

## Thỏa được và phi mâu thuẫn

::: corollary cor:psc-satisfiable-consistent (Tập thỏa được là phi mâu thuẫn)
Mỗi tập công thức thỏa được đều phi mâu thuẫn.
:::

::: proof
Cho $v$ thỏa $\Gamma$. Nếu $\Gamma \vdash \bot$ thì $\Gamma \models \bot$ theo @thm:psc-soundness, nên $\overline{v}(\bot) = 1$. Nhưng $\overline{v}(\bot) = 0$.
:::

::: lean cor:psc-satisfiable-consistent
:::

Vậy tập $\{p_n \to p_{n + 1} : n \in \mathbb{N}\}$ là phi mâu thuẫn: phép gán có giá trị $1$ trên mỗi biến thỏa nó. Ở đây tập vô hạn không gây rắc rối gì, vì một phép gán lo được mọi công thức của nó. Chiều đảo của @cor:psc-satisfiable-consistent là chiều khó, và nó là cốt lõi của tính đầy đủ.

::: proposition prop:psc-completeness-form (Hai dạng của tính đầy đủ)
Giả sử mỗi tập công thức phi mâu thuẫn đều thỏa được. Khi đó $\Gamma \models \varphi$ kéo theo $\Gamma \vdash \varphi$, với mỗi tập $\Gamma$ và mỗi công thức $\varphi$.
:::

::: proof
Giả sử $\Gamma \nvdash \varphi$. Theo phần 2 của @prop:psc-consistent-iff, $\Gamma \cup \{\neg \varphi\}$ là phi mâu thuẫn, nên theo giả thiết có một $v$ thỏa nó. $v$ này thỏa $\Gamma$ và cho $\varphi$ giá trị $0$, nên $\Gamma \not\models \varphi$.
:::

::: lean prop:psc-completeness-form
:::

Phần còn lại của chứng minh tính đầy đủ dựng một phép gán thỏa cho một tập phi mâu thuẫn $\Gamma$. Một phép gán quyết định mỗi biến, và do đó quyết định mỗi công thức: với mỗi $\varphi$, nó làm $\varphi$ hoặc $\neg \varphi$ đúng. Một tập phi mâu thuẫn không nhất thiết quyết định điều gì. Tập $\{p \vee q\}$ là phi mâu thuẫn, nhưng nó không chứa $p$ cũng không chứa $\neg p$, và nó không suy dẫn được công thức nào trong hai công thức đó. Mục tiếp theo mở rộng một tập phi mâu thuẫn cho tới khi nó quyết định mỗi công thức, và khi đó có thể đọc ra phép gán.

::: check chk:psc-consistent
1. $\{p \to q, q \to r, p, \neg r\}$ có phi mâu thuẫn không? Hãy đưa ra một phép suy dẫn hoặc một phép gán.
2. Chỉ ra rằng $\Gamma \cup \{\varphi\}$ và $\Gamma \cup \{\neg \varphi\}$ không thể cùng mâu thuẫn khi $\Gamma$ là phi mâu thuẫn.
3. Cho $\Gamma = \{p_0\} \cup \{p_n \to p_{n + 1} : n \in \mathbb{N}\}$. Tập con hữu hạn nào của $\Gamma$ suy dẫn được $p_3$?
:::
