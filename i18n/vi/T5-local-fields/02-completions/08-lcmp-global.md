---
title: "Các trường địa phương đến từ đâu"
source: content/T5-local-fields/02-completions/08-lcmp-global.md
source_hash: "d3a76c16"
translator: agent
reviewed_by: ""
---

## Một cận cho $e$ và $f$

Cho $L$ là một mở rộng hữu hạn bậc $n$ của $K$ với một giá trị tuyệt đối phi Archimedes, và xét trên $K$ hạn chế của giá trị tuyệt đối đó. Ta so sánh hai trường bằng hai số. Số thứ nhất là $e$, chỉ số của $\lvert K^\times \rvert$ trong $\lvert L^\times \rvert$. Trường thặng dư $k$ của $K$ là một trường con của trường thặng dư $\ell$ của $L$, và số thứ hai là $f$, bậc của $\ell$ trên $k$. Tới lúc này, cả hai số đều có thể là vô hạn.

::: lemma lem:lcmp-ef-bound (Cận $ef \leq n$) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $L$ là một mở rộng hữu hạn bậc $n$ của $K$, với một giá trị tuyệt đối phi Archimedes, và cho $e$ và $f$ như trên. Khi đó $ef \leq n$. Nói riêng, $e$ và $f$ hữu hạn.
:::

::: proof
Cho $x_1, \ldots, x_r \in \mathcal{O}_L$ có các lớp thặng dư trong $\ell$ độc lập tuyến tính trên $k$. Cho $y_1, \ldots, y_s \in L^\times$ có các giá trị tuyệt đối thuộc các lớp kề khác nhau của $\lvert K^\times \rvert$. Ta chứng tỏ rằng $rs$ tích $x_iy_j$ độc lập tuyến tính trên $K$. Khi đó $rs \leq n$, và từ đó suy ra khẳng định.

Trước hết, cho $a_1, \ldots, a_r \in K$ không cùng bằng 0. Ta khẳng định rằng $\lvert \sum a_ix_i \rvert = \max_i \lvert a_i \rvert$. Ta chia cho một $a_i$ có giá trị tuyệt đối lớn nhất. Khi đó mọi $a_i$ thuộc $\mathcal{O}_K$, và một trong số đó bằng 1. Lớp của $\sum a_ix_i$ trong $\ell$ là một tổ hợp tuyến tính của các phần tử độc lập với một hệ số bằng 1, nên nó khác 0. Vậy $\lvert \sum a_ix_i \rvert = 1$.

Bây giờ, đặt $z = \sum_j \bigl( \sum_i a_{ij}x_i \bigr) y_j$ với các $a_{ij} \in K$ không cùng bằng 0. Theo khẳng định trên, mỗi số hạng khác 0 của tổng này có giá trị tuyệt đối $\lvert a \rvert \lvert y_j \rvert$ với $a \in K^\times$. Với các $j$ khác nhau, các giá trị này thuộc các lớp kề khác nhau, nên chúng là các số khác nhau. Do đó có đúng một số hạng lớn nhất, và $z \neq 0$.
:::

Với $K = \mathbb{Q}$ và $L$ là một trường số, $e$ và $f$ là [[ramification-index-prime|chỉ số phân nhánh]] và [[residue-degree|bậc thặng dư]] của một iđêan nguyên tố. Bất đẳng thức có thể là ngặt: với $\mathbb{Q}(i)$ và một chỗ nằm trên 5, ta có $e = f = 1$ và $n = 2$. Hai chỗ nằm trên 5 chia nhau bậc của mở rộng. Chương 5 chứng tỏ rằng $L$ luôn có ít nhất một giá trị tuyệt đối thác triển giá trị tuyệt đối của $K$, và đếm các giá trị tuyệt đối đó.

::: corollary cor:lcmp-discrete-extension (Định giá rời rạc và trường thặng dư hữu hạn) {lean="none: chứng minh cần chặn ef không vượt quá n, mà thư viện này chưa phát biểu"}
Cho $L$ và $K$ như trong bổ đề. Nếu $K$ có định giá rời rạc thì $L$ cũng vậy. Nếu trường thặng dư của $K$ hữu hạn thì trường thặng dư của $L$ cũng vậy.
:::

::: proof
Cho $c < 1$ sinh ra $\lvert K^\times \rvert$. Với $y \in L^\times$, lũy thừa $\lvert y \rvert^e$ thuộc $\lvert K^\times \rvert$, nên $\lvert y \rvert$ thuộc nhóm sinh bởi $c^{1/e}$. Một nhóm con không tầm thường của một nhóm xiclic vô hạn là một nhóm xiclic vô hạn. Khẳng định thứ hai đúng vì $f$ hữu hạn.
:::

## Trường toàn cục

::: definition def:lcmp-global-field (Trường toàn cục)
Một **trường toàn cục** là một trường số hoặc một mở rộng hữu hạn của trường $\mathbb{F}_q(t)$ với $\mathbb{F}_q$ là một trường hữu hạn.
:::

::: lean def:lcmp-global-field
:::

::: proposition prop:lcmp-global (Các bổ sung đầy đủ của trường toàn cục) {lean="none: chứng minh cần tính hữu hạn của các trường thặng dư của một trường toàn cục, mà thư viện này chưa phát biểu"}
Cho $F$ là một trường toàn cục với một giá trị tuyệt đối phi Archimedes không tầm thường. Khi đó bổ sung đầy đủ của $F$ là một trường địa phương.
:::

::: proof
Đặt $F_0 = \mathbb{Q}$ nếu $F$ là một trường số, và $F_0 = \mathbb{F}_q(t)$ trong trường hợp còn lại. Trước hết, ta chứng tỏ rằng giá trị tuyệt đối không tầm thường trên $F_0$. Giả sử ngược lại rằng nó tầm thường trên đó. Mỗi $x \in F$ khác 0 thỏa mãn $x^n = -(c_{n - 1}x^{n - 1} + \cdots + c_0)$ với $n \geq 1$ và $c_i \in F_0$. Nếu $\lvert x \rvert > 1$ thì vế trái lớn hơn mỗi số hạng ở vế phải, mâu thuẫn. Điều tương tự đúng với $x^{-1}$. Vậy $\lvert x \rvert = 1$ với mọi $x \neq 0$, và giá trị tuyệt đối của $F$ là tầm thường.

Trên $\mathbb{Q}$, giá trị tuyệt đối tương đương với một giá trị tuyệt đối $p$-adic, theo @thm:padl-ostrowski. Định giá của nó rời rạc, và trường thặng dư của nó là $\mathbb{F}_p$. Trên $\mathbb{F}_q(t)$, nó tầm thường trên trường hữu hạn $\mathbb{F}_q$. Vậy theo @thm:labs-rational-places, nó ứng với một đa thức bất khả quy $P$ có hệ số cao nhất 1 hoặc với vô cực. Định giá của nó rời rạc, và trường thặng dư của nó là $\mathbb{F}_q[t]/(P)$ hoặc $\mathbb{F}_q$, một trường hữu hạn.

Theo @cor:lcmp-discrete-extension, $F$ có định giá rời rạc và trường thặng dư hữu hạn. Theo @prop:lcmp-invariants, bổ sung đầy đủ của nó cũng có các tính chất này, và nó đầy đủ.
:::

@fig:lcmp-global đặt hai trường hợp nhỏ nhất cạnh nhau. Quanh mỗi trường toàn cục $F$ có các trường địa phương $F_v$, một trường cho mỗi chỗ phi Archimedes. Một trường số còn có các bổ sung đầy đủ Archimedes, còn một mở rộng của $\mathbb{F}_q(t)$ thì không có (@prop:labs-characteristic-p). Ngược lại, mỗi trường địa phương là một bổ sung đầy đủ của một trường toàn cục. Chương 4 chứng tỏ điều này trong đặc số $p$, và Chương 5 trong đặc số 0.

::: figure fig:lcmp-global {fig=t5-lcmp-global width=0.95}
(a) $\mathbb{Q}$ và các bổ sung đầy đủ của nó, một trường cho mỗi số nguyên tố, cùng với $\mathbb{R}$. (b) $\mathbb{F}_2(t)$ và các bổ sung đầy đủ của nó tại bốn chỗ bậc 1 và 2, với $P = t^2 + t + 1$. Mỗi đường kết thúc ở tên của chỗ tương ứng, và các dấu chấm thay cho mọi chỗ khác. Số ở bên phải một trường là số $q$ các phần tử của trường thặng dư của nó. Trong (b), chỗ ở vô cực cùng loại với các chỗ khác.
:::

::: example ex:lcmp-gauss-completions (Các bổ sung đầy đủ của $\mathbb{Q}(i)$ và của $\mathbb{F}_3(\sqrt t)$)
Cho $w$ là một chỗ của $F = \mathbb{Q}(i)$ nằm trên số nguyên tố $p$. Với $p = 2$, ta có $2 = -i(1 + i)^2$, nên $e = 2$ và $f = 1$, và $1 + i$ là một phần tử đơn trị hóa của $F_w$. Các chữ số là 0 và 1. Với $p = 3$, trường thặng dư chứa một căn bậc hai của $-1$, nên $f = 2$ và $e = 1$. Phần tử đơn trị hóa là 3, và các chữ số là chín số $a + bi$ với $a, b \in \{0, 1, 2\}$.

Với $p = 5$, ta có $e = f = 1$. Khi đó 5 là một phần tử đơn trị hóa của $F_w$, và $0, 1, 2, 3, 4$ là các chữ số. Theo @thm:lcmp-expansion, mỗi phần tử của $F_w$ là một chuỗi $\sum s_i5^i$, tức là một phần tử của $\mathbb{Q}_5$. Vậy $F_w = \mathbb{Q}_5$, như trong @ex:lcmp-gaussian. Lập luận này là tổng quát: nếu $e = f = 1$ thì $F_w$ là bổ sung đầy đủ của $F_0$.

Trường $\mathbb{F}_3(\sqrt t)$ là một trường các hàm hữu tỉ theo $s = \sqrt t$. Trên chỗ $t$ của $\mathbb{F}_3(t)$, nó có chỗ $s$ với $s^2 = t$, nên $e = 2$. Bổ sung đầy đủ là $\mathbb{F}_3((s))$, một mở rộng bậc 2 của $\mathbb{F}_3((t))$.
:::

::: check chk:lcmp-global
1. Cho $L = \mathbb{Q}(\sqrt[3]{2})$ và lấy một giá trị tuyệt đối trên $L$ thác triển giá trị tuyệt đối 2-adic. Chứng tỏ rằng $e = 3$ và $f = 1$.
2. Vì sao $\mathbb{Q}(t)$ không phải là một trường toàn cục? Hãy nêu một bổ sung đầy đủ của nó không compact địa phương.
3. Tìm $e$ và $f$ khi giá trị tuyệt đối của $L$ là tầm thường.
:::
