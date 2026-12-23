---
title: Tính biểu diễn được
source: content/F5-computability/09-incompleteness-theorems/03-ginc-representability.md
source_hash: "80ad7c49"
translator: agent
reviewed_by: ""
---

F2 đã phát biểu rằng mọi hàm tính được đều biểu diễn được trong $\mathsf{Q}$ (@prop:inc-representability), và dựng bổ đề đường chéo trên điều đó. Mục này chứng minh nó. Một định nghĩa $\Sigma_1$ của đồ thị là chưa đủ: $\mathsf{Q}$ chứng minh $\mathrm{Graph}_P(\bar{n}, \bar{m})$ với $m$ đúng, nhưng nó còn phải loại bỏ mọi $y$ khác, kể cả các phần tử của các mô hình không chuẩn. Mẹo ở đây là đòi hỏi nhân chứng nhỏ nhất, và muốn vậy thì $\mathsf{Q}$ phải so sánh được một phần tử với một số hạng số.

Viết $x \preceq y$ cho công thức $\exists v \, (v + x = y)$. Trong $\mathfrak{N}$, nó nói rằng $x \leq y$. Biến $v$ đứng ở bên trái, nơi các tiên đề Q4 và Q5 của @def:pa-robinson tính toán được với một số hạng số ở bên phải: $\mathsf{Q} \vdash a + \bar{n} = S^n(a)$ với mỗi $n$, bằng quy nạp theo $n$ ở bên ngoài lý thuyết.

::: lemma lem:ginc-order (So sánh với các số hạng số) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
Với mỗi $n \in \mathbb{N}$:

1. $\mathsf{Q} \vdash x \preceq \bar{n} \to (x = \bar{0} \vee x = \bar{1} \vee \dots \vee x = \bar{n})$;
2. $\mathsf{Q} \vdash x \preceq \bar{n} \vee \bar{n} \preceq x$.
:::

::: proof
Làm việc trong một mô hình của $\mathsf{Q}$ và dùng quy nạp theo $n$. Với phần 1 khi $n = 0$, cho $v + x = 0$. Nếu $x \neq 0$ thì $x = S(u)$ theo Q3, và $v + S(u) = S(v + u) \neq 0$ theo Q5 và Q1. Với bước quy nạp, cho $v + x = S(\bar{n})$. Nếu $x = 0$ thì xong. Trong trường hợp còn lại, $x = S(u)$, nên $S(v + u) = S(\bar{n})$ và $v + u = \bar{n}$ theo Q2. Theo giả thiết quy nạp, $u$ là một trong các $\bar{0}, \dots, \bar{n}$, nên $x$ là một trong các $\bar{1}, \dots, \overline{n + 1}$.

Với phần 2 khi $n = 0$, $x + 0 = x$ theo Q4, nên $\bar{0} \preceq x$. Với bước quy nạp, giả sử $x \preceq \bar{n}$. Khi đó $x = \bar{k}$ với $k \leq n$ theo phần 1, và $\overline{n + 1 - k} + \bar{k} = \overline{n + 1}$ theo @prop:pa-numerals. Trong trường hợp còn lại, $v + \bar{n} = x$. Nếu $v = 0$ thì $x = \bar{n}$ và $\bar{1} + x = \overline{n + 1}$. Nếu $v = S(u)$ thì $x = S^{n+1}(u) = u + \overline{n + 1}$, nên $\overline{n + 1} \preceq x$.
:::

::: theorem thm:ginc-representability (Định lý biểu diễn) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
Mọi hàm toàn phần tính được $f : \mathbb{N}^k \to \mathbb{N}$ đều biểu diễn được trong $\mathsf{Q}$, và mọi tập quyết định được $R \subseteq \mathbb{N}^k$ cũng vậy (@def:inc-representable).
:::

::: proof
Lấy $k = 1$; nhiều đầu vào hơn không thay đổi gì. Theo @prop:ginc-graph, $f(n) = m$ khi và chỉ khi $\mathfrak{N} \models \exists c \, \exists d \, \exists t \, \varphi[n, m]$ với một công thức bị chặn $\varphi(x, y, c, d, t)$. Cho $\theta(x, y, w)$ là
$$ y < S(w) \wedge \exists c < S(w) \, \exists d < S(w) \, \exists t < S(w) \; \varphi(x, y, c, d, t) . $$
Nó bị chặn, và $f(n) = m$ khi và chỉ khi $\theta(n, m, w)$ đúng với một $w$ nào đó, và khi đó đúng với mọi $w$ lớn hơn. Cho
$$ \psi(x, y) = \exists w \, \bigl( \theta(x, y, w) \wedge \forall z \, (z \preceq w \to \forall u \, (\theta(x, u, z) \to u = y)) \bigr) . $$
Cố định $n$, cho $m = f(n)$, và cho $w_0$ thỏa mãn $\theta(n, m, w_0)$.

Thứ nhất, $\mathsf{Q} \vdash \psi(\bar{n}, \bar{m})$ với nhân chứng $\bar{w}_0$. Câu $\theta(\bar{n}, \bar{m}, \bar{w}_0)$ đúng và bị chặn, nên $\mathsf{Q}$ chứng minh nó (@prop:pa-delta-zero-absolute). Nếu $z \preceq \bar{w}_0$ thì $z = \bar{j}$ với $j \leq w_0$ theo @lem:ginc-order. Nếu $\theta(\bar{n}, u, \bar{j})$ thì $u < S(\bar{j})$, nên $u = \bar{l}$ với $l \leq j$ theo @prop:pa-numerals. Với $l \neq m$, câu bị chặn $\theta(\bar{n}, \bar{l}, \bar{j})$ sai, và $\mathsf{Q}$ bác bỏ nó. Vậy $u = \bar{m}$.

Thứ hai, $\mathsf{Q} \vdash \forall y \, (\psi(\bar{n}, y) \to y = \bar{m})$. Cho $\psi(\bar{n}, b)$ đúng trong một mô hình của $\mathsf{Q}$, với nhân chứng $a$. Theo @lem:ginc-order, $\bar{w}_0 \preceq a$ hoặc $a \preceq \bar{w}_0$. Trong trường hợp thứ nhất, lấy $z = \bar{w}_0$ và $u = \bar{m}$: khi đó $\bar{m} = b$. Trong trường hợp thứ hai, $a = \bar{j}$ với một $j \leq w_0$ nào đó. Khi đó $\theta(\bar{n}, b, \bar{j})$ cho $b = \bar{l}$ với $l \leq j$, và $\theta(\bar{n}, \bar{l}, \bar{j})$ đúng, nên $l = m$.

Với một tập quyết định được $R$, cho $\psi$ biểu diễn hàm chỉ thị $\chi_R$ của nó. Khi đó $\psi(x, \bar{1})$ biểu diễn $R$, vì $\mathsf{Q} \vdash \bar{0} \neq \bar{1}$.
:::

Vậy bổ đề đường chéo của F2 (@thm:inc-diagonal), cùng mọi thứ được dựng trên nó ở đó, giờ đây dựa trên các chứng minh. Công thức $\psi$ đã chứa sẵn ý tưởng của mục tiếp theo. Nó đòi hỏi một nhân chứng không có đối thủ nào nhỏ hơn, và @lem:ginc-order cho phép $\mathsf{Q}$ so sánh hai thứ đó.

Với một hàm bộ phận tính được, cùng công thức $\psi$ đó cho ít hơn. Khi $f(n)$ không xác định, $\mathsf{Q}$ không chứng minh câu $\psi(\bar{n}, \bar{m})$ nào, nhưng nó cũng không nhất thiết bác bỏ chúng.

::: check chk:ginc-representability
1. Vì sao $\mathsf{Q}$ chứng minh $a + \bar{2} = S(S(a))$? Cùng chứng minh đó sẽ cần gì cho $\bar{2} + a$?
2. Trong chứng minh, vì sao $\theta$ chứa thành phần hội $y < S(w)$?
3. Dùng @lem:ginc-order để chứng tỏ $\mathsf{Q} \vdash x \preceq \bar{2} \vee \bar{3} \preceq x$.
:::
