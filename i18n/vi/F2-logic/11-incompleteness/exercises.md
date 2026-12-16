---
title: Bài tập
source: content/F2-logic/11-incompleteness/exercises.md
source_hash: "0176a7a6"
translator: agent
reviewed_by: ""
---

::: exercise exr:inc-code {level=1}
1. Viết các xâu chính thức của các công thức $\forall x \, (x = x)$, $0 < S(0)$ và $(\bot \to \bot)$, và các số Gödel của chúng dưới dạng tích các lũy thừa nguyên tố.
2. Công thức nào có số Gödel $2^3 \cdot 3^{10} \cdot 5^{13} \cdot 7^{13}$?
:::

::: exercise exr:inc-decode {level=1}
Với mỗi số, hãy xác định nó có phải là mã của một dãy không, có phải là số Gödel của một xâu ký hiệu không, và có phải là số Gödel của một công thức không. Nêu tên công thức khi có.

1. $72$
2. $100$
3. $108$
4. $2 \cdot 3$
5. $2^{10} \cdot 3^{18} \cdot 5^{13}$
:::

::: exercise exr:inc-beta-values {level=1}
1. Tính $\beta(1000, 3, i)$ với $i = 0, 1, 2, 3$.
2. Kiểm tra rằng $\beta(763\,101, 6, i)$ bằng $3, 1, 4, 1, 5$ với $i = 0, \dots, 4$.
3. Chỉ ra rằng $\beta(c, 0, i) = 0$ với mọi $c$ và $i$.
:::

::: exercise exr:inc-injective {level=2}
Thay đổi @def:inc-godel-number và dùng số mũ $a_i$ thay cho $a_i + 1$.

1. Chỉ ra rằng khi đó các dãy $(1)$ và $(1, 0)$ có cùng mã.
2. Chỉ ra rằng mã mới vẫn đơn ánh trên các dãy có mọi phần tử đều ít nhất bằng $1$, và do đó trên các xâu ký hiệu.
3. Chỉ ra rằng nó đơn ánh trên các dãy có phần tử cuối khác $0$. Mã của các phép suy dẫn có còn xác định các phép suy dẫn không?
:::

::: exercise exr:inc-find-beta {level=2}
1. Chạy @alg:inc-beta bằng tay trên dãy $2, 0, 1$. Cho biết $s$, $d$, các môđun, và các giá trị của $t$, $c$ và $M$ sau mỗi bước.
2. Kết quả có phải là $c$ nhỏ nhất với $\beta(c, d, i) = 2, 0, 1$ cho $d$ này không?
:::

::: exercise exr:inc-double {level=2}
1. Chỉ ra rằng công thức $y = x + x$ biểu diễn hàm $n \mapsto 2n$ trong $\mathsf{Q}$.
2. Chỉ ra rằng công thức $x_1 < x_2$ biểu diễn tập $\{ (n, m) : n < m \}$ trong $\mathsf{Q}$.
3. Các số Fibonacci là $F_0 = 0$, $F_1 = 1$ và $F_{i + 2} = F_i + F_{i + 1}$. Viết một công thức theo cách của @sec:inc-beta định nghĩa tập $\{ (x, y) : y = F_x \}$ trong $\mathfrak{N}$.
:::

::: exercise exr:inc-formula-codes {level=2}
Mô tả các chương trình quyết định tính thuộc vào mỗi tập sau, và cho biết chúng dùng @prop:inc-coding-injective ở đâu.

1. Tập các số Gödel của các công thức.
2. Tập các số Gödel của các câu.
3. Tập các số Gödel của các tiên đề của $\mathsf{Q}$.
:::

::: exercise exr:inc-con-pa {level=2}
Cho $T = \mathsf{PA} \cup \{\neg \mathrm{Con}_{\mathsf{PA}}\}$.

1. Chỉ ra rằng $T$ phi mâu thuẫn.
2. Chỉ ra rằng $T$ không $\omega$-phi mâu thuẫn.
3. $T$ có đúng trong $\mathfrak{N}$ không? Điều này nói gì về phần 2 của @thm:inc-first?
:::

::: exercise exr:inc-compute {level=2 compute=true}
Dùng gói examples/F2/godel.

1. Tính số Gödel của tiên đề Q1, $\forall x \, \neg (S(x) = 0)$. Nó có bao nhiêu chữ số thập phân? Giải mã nó trở lại.
2. Tính $\mathrm{num}(n)$ với $n = 0, \dots, 5$, và số chữ số của mỗi số.
3. Chạy @alg:inc-beta trên $3, 1, 4, 1, 5$, và so sánh $c$ của nó với $c = 763\,101$ của @fig:inc-beta.
:::

::: exercise exr:inc-beta-lcm {level=3}
1. Chỉ ra rằng chứng minh của @thm:inc-beta vẫn đúng khi lấy $d$ bằng bội chung nhỏ nhất của $1, 2, \dots, s$ thay cho $s!$.
2. Chỉ ra rằng $d = s$ không phải lúc nào cũng dùng được: với dãy $1, 0, 0, 0$, với $s = 3$, không có $c$ nào có $\beta(c, 3, i) = 1, 0, 0, 0$.
:::

::: exercise exr:inc-diagonal-parameters {level=3}
Chứng minh bổ đề đường chéo có tham số: với mỗi công thức $\psi(y, z_1, \dots, z_j)$ có một công thức $\chi(z_1, \dots, z_j)$ với
$$ \mathsf{Q} \vdash \chi \leftrightarrow \psi(\overline{\ulcorner \chi \urcorner}, z_1, \dots, z_j) . $$
Định nghĩa hàm $\mathrm{diag}$ cho các công thức có các biến tự do $x, z_1, \dots, z_j$, và đi theo chứng minh của @thm:inc-diagonal.
:::

::: exercise exr:inc-tarski-models {level=3}
1. Cho $\mathfrak{M}$ là một mô hình của $\mathsf{Q}$. Chỉ ra rằng không có công thức $\mathrm{True}(y)$ nào sao cho với mỗi câu $\sigma$, $\mathfrak{M} \models \mathrm{True}(\overline{\ulcorner \sigma \urcorner})$ khi và chỉ khi $\mathfrak{M} \models \sigma$.
2. Suy ra rằng không có công thức $\mathrm{True}(y)$ nào có $\mathsf{Q} \vdash \mathrm{True}(\overline{\ulcorner \sigma \urcorner}) \leftrightarrow \sigma$ với mỗi câu $\sigma$.
:::

::: exercise exr:inc-th-not-listable {level=3}
1. Chỉ ra rằng không chương trình nào liệt kê được các câu của $\operatorname{Th}(\mathfrak{N})$. Dùng việc lý thuyết này đầy đủ, @prop:inc-representability và @thm:inc-tarski.
2. Chỉ ra rằng có một chương trình liệt kê các câu $\Sigma_1$ đúng của $\mathcal{L}_A$.
:::

::: exercise exr:inc-rosser {level=3}
Cho $z \leq x$ là viết tắt của $\exists v \, (v + z = x)$.

1. Chứng minh bằng quy nạp theo $n$ rằng với mỗi $n \in \mathbb{N}$, $\mathsf{Q} \vdash \forall z \, (z \leq \bar{n} \to z = \bar{0} \vee \dots \vee z = \bar{n})$ và $\mathsf{Q} \vdash \forall x \, (x = \bar{0} \vee \dots \vee x = \bar{n} \vee \bar{n} \leq x)$.
2. Chứng minh @cor:inc-rosser.
:::

::: exercise exr:inc-godel-paper {level=4 source=godel1931}
Đọc mục 2 của [@godel1931]. So sánh cách mã hóa ký hiệu và dãy ở đó với @def:inc-godel-number, và mô tả cách bài báo đi tới quan hệ “$x$ là một công thức chứng minh được” qua một chuỗi định nghĩa.
:::

::: exercise exr:inc-smith {level=4 source=smith2013}
Đọc phần trình bày về các điều kiện suy dẫn được trong [@smith2013]. Giải thích vì sao D1 đúng với $\mathsf{Q}$, trong khi chứng minh của D3 cần các tiên đề quy nạp của $\mathsf{PA}$.
:::
