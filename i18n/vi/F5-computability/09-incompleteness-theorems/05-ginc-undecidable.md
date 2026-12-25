---
title: Các lý thuyết không quyết định được
source: content/F5-computability/09-incompleteness-theorems/05-ginc-undecidable.md
source_hash: "60ac0627"
translator: agent
reviewed_by: ""
---

@thm:ginc-undecidable nói về các lý thuyết chứa $\mathsf{Q}$. Mục này mang tính không quyết định được đi xa hơn: tới các lý thuyết chỉ cần phi mâu thuẫn với $\mathsf{Q}$, và qua các phép diễn giải tới các số nguyên và các số hữu tỉ.

::: definition def:ginc-essentially-undecidable (Lý thuyết không quyết định được) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
Một lý thuyết $T$ là **không quyết định được** khi tập các định lý của nó không quyết định được. Một lý thuyết phi mâu thuẫn $T$ là **không quyết định được một cách cốt yếu** khi mọi lý thuyết phi mâu thuẫn $T' \supseteq T$ trong cùng ngôn ngữ đều không quyết định được.
:::

::: proposition prop:ginc-q-essentially ($\mathsf{Q}$ không quyết định được một cách cốt yếu) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
$\mathsf{Q}$ không quyết định được một cách cốt yếu. Hơn nữa, mọi lý thuyết $T$ trong $\mathcal{L}_A$ sao cho $T \cup \mathsf{Q}$ phi mâu thuẫn đều không quyết định được. Đặc biệt, tập các câu hằng đúng của $\mathcal{L}_A$ không quyết định được.
:::

::: proof
Khẳng định thứ nhất là phần 1 của @thm:ginc-undecidable. Với khẳng định thứ hai, cho $\bigwedge \mathsf{Q}$ là hội của tám tiên đề của $\mathsf{Q}$. Khi đó $T \cup \mathsf{Q} \vdash \sigma$ khi và chỉ khi $T \vdash \bigwedge \mathsf{Q} \to \sigma$. Nếu $T$ quyết định được thì $T \cup \mathsf{Q}$ cũng vậy, mà lý thuyết này phi mâu thuẫn và chứa $\mathsf{Q}$. Với khẳng định cuối, lấy $T = \emptyset$.
:::

Khẳng định cuối là định lý Church (@thm:rice-church) cho ngôn ngữ $\mathcal{L}_A$. Chương 7 đã chứng minh nó từ các lần chạy của máy Turing, còn ở đây nó đến từ số học, như trong @cor:inc-church. Chứng minh cần $\mathsf{Q}$ là hữu hạn. Dù vậy nó vẫn bao gồm $\mathsf{PA}$, vì một lý thuyết phi mâu thuẫn với $\mathsf{PA}$ thì phi mâu thuẫn với $\mathsf{Q}$.

## Các phép diễn giải

Một phép diễn giải $\mathfrak{N}$ trong một cấu trúc $\mathfrak{A}$ (@def:dfn-interpretation) dịch mỗi câu $\sigma$ của $\mathcal{L}_A$ thành một câu $\sigma^*$ về $\mathfrak{A}$, và phép dịch này tính được. @prop:dfn-interpretation-transfer nói rằng $\mathfrak{N} \models \sigma$ khi và chỉ khi $\mathfrak{A} \models \sigma^*$.

::: proposition prop:ginc-interpretation (Các phép diễn giải mang theo tính không quyết định được) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất, cũng không có phép diễn giải một lý thuyết trong một lý thuyết khác"}
Cho $\mathfrak{N}$ diễn giải được trong $\mathfrak{A}$. Khi đó mọi lý thuyết $T$ với $\mathfrak{A} \models T$ đều không quyết định được. Đặc biệt, $\operatorname{Th}(\mathfrak{A})$ không quyết định được.
:::

::: proof
Cho $\chi$ là hội của các bản dịch của tám tiên đề của $\mathsf{Q}$. Thêm vào đó các câu nói rằng các công thức của phép diễn giải định nghĩa một miền, một quan hệ tương đương tương thích với các công thức khác, và các hàm. Cho $C$ là tập các $\sigma$ với $T \vdash \chi \to \sigma^*$. Nếu $\mathsf{Q} \vdash \sigma$ thì mỗi mô hình $\mathfrak{M}$ của $T$ và $\chi$ diễn giải một mô hình của $\mathsf{Q}$, mô hình này thỏa mãn $\sigma$, nên $\mathfrak{M} \models \sigma^*$. Vậy $\sigma \in C$. Nếu $\mathsf{Q} \vdash \neg \sigma$ thì $\mathfrak{N} \models \neg \sigma$, nên $\mathfrak{A} \models \chi \wedge \neg \sigma^*$, và $\sigma \notin C$ vì $\mathfrak{A} \models T$. Nếu $T$ quyết định được thì $C$ sẽ quyết định được, trái với @thm:ginc-undecidable.
:::

Theo định lý bốn bình phương của Lagrange, các số tự nhiên chính là các số nguyên dạng $a^2 + b^2 + c^2 + e^2$. Vậy công thức $\exists a \, \exists b \, \exists c \, \exists e \, (x = a \cdot a + b \cdot b + c \cdot c + e \cdot e)$ định nghĩa $\mathbb{N}$ trong $(\mathbb{Z}, +, \cdot)$. Phép diễn giải cũng cần $0$, $S$ và $<$ mà không dùng tham số (@def:dfn-interpretation). Ở đây $0$ là phần tử $x$ với $x + x = x$, $1$ là đơn vị, $S(x) = x + 1$, và $x < y$ nói rằng $\exists a \, \exists b \, \exists c \, \exists e \, (y = x + 1 + a \cdot a + b \cdot b + c \cdot c + e \cdot e)$. Mệnh đề cho ta các điều sau.

- $\operatorname{Th}(\mathbb{Z}, +, \cdot)$ không quyết định được.
- Lý thuyết các vành giao hoán không quyết định được, vì $\mathbb{Z}$ là một mô hình của nó.

::: proposition prop:ginc-robinson-q (J. Robinson, phát biểu) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Tập $\mathbb{Z}$ định nghĩa được trong trường $(\mathbb{Q}, +, \cdot)$. Do đó $\operatorname{Th}(\mathbb{Q}, +, \cdot)$ và lý thuyết các trường không quyết định được [@robinson1949].
:::

Công thức của Robinson dùng số học của các dạng toàn phương trên $\mathbb{Q}$, và chương này không chứng minh nó. @fig:ginc-interpretations tập hợp các lý thuyết của mục này.

::: figure fig:ginc-interpretations {fig=f5-ginc-interpretations width=1.0}
Các lý thuyết không quyết định được và quyết định được. Một mũi tên từ $\mathfrak{B}$ tới $\mathfrak{A}$ nghĩa là $\mathfrak{B}$ diễn giải được trong $\mathfrak{A}$, và tính không quyết định được di chuyển theo nó. $\mathfrak{N}$ nằm trong $\mathbb{Z}$ nhờ bốn bình phương và $\mathbb{Z}$ nằm trong $\mathbb{Q}$ nhờ công thức của Robinson. Số học Presburger $\mathsf{Pr}$ và trường số thực là quyết định được.
:::

Ở phía bên kia là số học Presburger $\mathsf{Pr}$, trong ngôn ngữ của $(\mathbb{N}, 0, S, +, <)$, vốn quyết định được (@thm:pa-presburger-complete), và lý thuyết của $(\mathbb{R}, +, \cdot)$, mà Tarski đã quyết định bằng phép khử lượng từ [@tarski1951]. Phép nhân không định nghĩa được từ phép cộng trong $\mathbb{N}$ (@prop:pa-mul-not-definable), và trong $\mathbb{R}$ các số nguyên không định nghĩa được. Vậy chính sự kết hợp của $+$ và $\cdot$ trên các số nguyên làm cho số học không quyết định được. Chứng minh của @thm:ginc-undecidable thất bại với $\mathsf{Pr}$ tại @prop:ginc-graph: hàm $\beta$ cần phép nhân.

::: check chk:ginc-undecidable
1. Lý thuyết rỗng trong $\mathcal{L}_A$ có không quyết định được một cách cốt yếu không?
2. Hãy nêu một lý thuyết quyết định được trong $\mathcal{L}_A$ chứa $\mathsf{Q}$, hoặc giải thích vì sao không có lý thuyết nào như vậy.
3. Vì sao phép diễn giải $\mathfrak{N}$ trong $\mathbb{Z}$ cần phép nhân?
:::
