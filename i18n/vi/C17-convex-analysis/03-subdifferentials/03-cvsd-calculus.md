---
title: "Quy tắc tổng và quy tắc dây chuyền"
source: content/C17-convex-analysis/03-subdifferentials/03-cvsd-calculus.md
source_hash: "cff6c1c7"
translator: agent
reviewed_by: ""
---

Cho $A = \{ (s, t) : t \ge s^2 \}$ và $B = \{ (s, t) : t \le 0 \}$ trong $\mathbb{R}^2$. Hai tập này chỉ gặp nhau tại $0$. Nón pháp tuyến của $A \cap B$ tại $0$ có phải là tổng của hai nón pháp tuyến không? Mục này cho thấy câu trả lời là có ngay khi một trong hai hàm liên tục tại một điểm chung, còn ở đây câu trả lời là không.

## Quy tắc tổng

Bao hàm $\partial f(x) + \partial g(x) \subseteq \partial (f + g)(x)$ luôn đúng: ta cộng hai bất đẳng thức @eq:cvsd-subgradient. Bao hàm ngược lại cần một giả thiết. Chứng minh của nó là chỗ duy nhất trong mục này dùng trực tiếp một định lý tách.

::: theorem thm:cvsd-sum-rule (Quy tắc tổng Moreau-Rockafellar) {lean="none: Mathlib không có dưới vi phân của một hàm nhận giá trị thực mở rộng trên một không gian lồi địa phương"}
Cho $X$ là một không gian lồi địa phương, và cho $f, g \colon X \to (-\infty, +\infty]$ lồi. Giả sử tồn tại $\bar x \in \operatorname{dom} f \cap \operatorname{dom} g$ sao cho $f$ hữu hạn và liên tục tại $\bar x$. Khi đó $\partial (f + g)(x) = \partial f(x) + \partial g(x)$ với mọi $x \in X$.
:::

::: proof
Cho $y \in \partial (f + g)(x)$. Khi đó $x \in \operatorname{dom} f \cap \operatorname{dom} g$. Đặt
$$ f_1(u) = f(x + u) - f(x) - \langle u, y \rangle , \qquad g_1(u) = g(x + u) - g(x) . $$
Hai hàm này lồi, $f_1(0) = g_1(0) = 0$, và $f_1 + g_1 \ge 0$ theo cách chọn $y$. Cho $\bar u = \bar x - x$. Khi đó $f_1$ liên tục tại $\bar u$, và $g_1(\bar u)$ hữu hạn.

Cho $C_1$ là phần trong của $\operatorname{epi} f_1$ trong $X \times \mathbb{R}$. Có một lân cận $V$ của $\bar u$ với $f_1 < f_1(\bar u) + 1$ trên $V$, nên $V \times (f_1(\bar u) + 1, \infty) \subseteq C_1$, và $C_1$ không rỗng. Nó mở, và nó lồi vì là phần trong của một tập lồi. Cho $C_2 = \{ (u, s) : u \in \operatorname{dom} g_1 , \ s \le -g_1(u) \}$, một tập lồi. Một điểm $(u, s) \in C_1$ thỏa mãn $(u, s - \eta) \in \operatorname{epi} f_1$ với một $\eta > 0$ nhỏ nào đó, nên $s > f_1(u) \ge -g_1(u)$. Do đó $C_1 \cap C_2 = \emptyset$.

Phần 1 của @thm:csep-separation, trong không gian lồi địa phương $X \times \mathbb{R}$, cho $w \in X^*$, $\beta \in \mathbb{R}$ và $\alpha$ với
$$ \langle u, w \rangle - \beta s < \alpha \ \text{ trên } C_1 , \qquad \langle u, w \rangle - \beta s \ge \alpha \ \text{ trên } C_2 . $$
Mỗi điểm của $\operatorname{epi} f_1$ là một giới hạn của các điểm của $C_1$. Cho $U \subseteq \operatorname{epi} f_1$ mở với $(a, r) \in U$, và cho $(c, q) \in \operatorname{epi} f_1$. Với $0 < \lambda \le 1$, tập mở $(1 - \lambda)(c, q) + \lambda U$ nằm trong $\operatorname{epi} f_1$, nên $(1 - \lambda)(c, q) + \lambda (a, r) \in C_1$, và điểm này dần tới $(c, q)$ khi $\lambda \to 0$. Vậy bất đẳng thức thứ nhất đúng với dấu $\le$ trên $\operatorname{epi} f_1$. Điểm $(0, 0)$ thuộc $\operatorname{epi} f_1$ và thuộc $C_2$, nên $\alpha = 0$. Các điểm $(0, s)$ với $s > 0$ thuộc $\operatorname{epi} f_1$, nên $\beta \ge 0$.

Giả sử $\beta = 0$. Điểm $(\bar u, f_1(\bar u) + 2)$ của $C_1$ cho $\langle \bar u, w \rangle < 0$, và điểm $(\bar u, -g_1(\bar u))$ của $C_2$ cho $\langle \bar u, w \rangle \ge 0$. Đây là một mâu thuẫn, nên $\beta > 0$, và sau khi co giãn ta có thể coi $\beta = 1$. Trên $\operatorname{epi} f_1$, điều này cho $f_1(u) \ge \langle u, w \rangle$, nên $w \in \partial f_1(0)$ và $y + w \in \partial f(x)$. Trên $C_2$ với $s = -g_1(u)$, nó cho $g_1(u) \ge -\langle u, w \rangle$, nên $-w \in \partial g(x)$. Do đó $y = (y + w) + (-w) \in \partial f(x) + \partial g(x)$.
:::

## Quy tắc dây chuyền

Với một ánh xạ tuyến tính bị chặn $A \colon X \to Y$ giữa hai không gian định chuẩn, toán tử liên hợp $A^* \colon Y^* \to X^*$ thỏa mãn $\langle x, A^* b \rangle = \langle A x, b \rangle$.

::: corollary cor:cvsd-chain-rule (Quy tắc dây chuyền) {lean="none: Mathlib không có dưới vi phân của một hàm nhận giá trị thực mở rộng trên một không gian định chuẩn"}
Cho $X$ và $Y$ là các không gian định chuẩn, cho $A \colon X \to Y$ bị chặn và tuyến tính, và cho $f \colon Y \to (-\infty, +\infty]$ lồi. Giả sử $f$ hữu hạn và liên tục tại một điểm $A \bar x$ nào đó của miền giá trị của $A$. Khi đó $\partial (f \circ A)(x) = A^* \partial f(A x)$ với mọi $x \in X$.
:::

::: proof
Nếu $b \in \partial f(A x)$, thì $f(A u) \ge f(A x) + \langle A u - A x, b \rangle = f(Ax) + \langle u - x, A^* b \rangle$, nên $A^* b \in \partial (f \circ A)(x)$. Để có chiều ngược lại, ta làm việc trên $X \times Y$, có không gian đối ngẫu là $X^* \times Y^*$. Cho $F(u, v) = f(v)$, và cho $G$ là hàm chỉ của đồ thị $\Gamma = \{ (u, A u) \}$, một không gian con đóng. Khi đó $F$ liên tục tại $(\bar x, A \bar x) \in \Gamma$, và $(F + G)(u, v) = f(A u)$ trên $\Gamma$. Vậy $y \in \partial (f \circ A)(x)$ cho $(y, 0) \in \partial (F + G)(x, A x)$. Theo @thm:cvsd-sum-rule, $(y, 0) = (0, b) + (a, c)$ với $b \in \partial f(A x)$ và $(a, c)$ thuộc nón pháp tuyến của $\Gamma$. Vì $\Gamma$ là một không gian con, $(a, c)$ triệt tiêu trên $\Gamma$: $\langle u, a \rangle + \langle A u, c \rangle = 0$ với mọi $u$, nên $a = -A^* c$. Từ $c = -b$ ta được $y = a = A^* b$.
:::

## Quy tắc max

::: proposition prop:cvsd-max-rule (Dưới vi phân của một hàm max) {lean="none: Mathlib không có dưới vi phân của một hàm lồi trên một không gian định chuẩn"}
Cho $X$ là một không gian định chuẩn, cho $f_1, \dots, f_m \colon X \to (-\infty, +\infty]$ lồi, hữu hạn và liên tục tại $x$, và cho $f = \max_i f_i$. Cho $I = \{ i : f_i(x) = f(x) \}$. Khi đó
$$ \partial f(x) = \operatorname{conv} \bigcup_{i \in I} \partial f_i(x) . $$
:::

::: proof
Với $i \notin I$, tính liên tục giữ cho $f_i(x + t d) < f(x + t d)$ với $t > 0$ nhỏ. Vậy với $t$ nhỏ, tỉ sai phân của $f$ là tỉ sai phân lớn nhất trong các tỉ sai phân của $f_i$ với $i \in I$, và $f'(x; d) = \max_{i \in I} f_i'(x; d)$. Các tập $\partial f_i(x)$ compact yếu-sao và lồi theo @thm:cvsd-max-formula. Bao lồi $K$ của hợp của chúng là ảnh của một tập compact, tích của một đơn hình và các tập này, qua một ánh xạ liên tục, nên nó compact yếu-sao và đóng yếu-sao. Hàm tựa của nó là $\max_{i \in I} f_i'(x; d)$. Hàm $f$ liên tục tại $x$, nên theo @thm:cvsd-max-formula, $\partial f(x)$ có hàm tựa $f'(x; d)$. Phần 3 của @prop:csep-support-function, áp dụng cho cặp $(X^*, X)$, cho $\partial f(x) = K$.
:::

Với $f(x) = \max(x_1, x_2, -x_1 - x_2)$ trên $\mathbb{R}^2$, cả ba mảnh đều tích cực tại $0$, và $\partial f(0)$ là tam giác với các đỉnh $(1, 0)$, $(0, 1)$ và $(-1, -1)$. Nó chứa $0$, nên $0$ là một điểm cực tiểu của $f$. Tại $(1, 1)$ chỉ hai mảnh đầu tích cực, và $\partial f(1, 1)$ là đoạn thẳng từ $(1, 0)$ tới $(0, 1)$.

## Quy tắc tổng có thể không đúng

::: example ex:cvsd-sum-fails (Hai tập chạm nhau)
Cho $A = \{ (s, t) : t \ge s^2 \}$ và $B = \{ (s, t) : t \le 0 \}$, như trong @fig:cvsd-sum-fails. Một cặp $(a, b)$ thuộc $N_A(0)$ khi $a s + b t \le 0$ với mọi $t \ge s^2$. Các $t$ lớn cho $b \le 0$, và $t = s^2$ cho $a s + b s^2 \le 0$ với mọi $s$, nên $a = 0$. Vậy $N_A(0) = \{ 0 \} \times (-\infty, 0]$. Tương tự, $N_B(0) = \{ 0 \} \times [0, \infty)$. Nhưng $A \cap B = \{ 0 \}$, nên $\partial (\iota_A + \iota_B)(0) = N_{\{0\}}(0) = \mathbb{R}^2$, và
$$ \partial \iota_A(0) + \partial \iota_B(0) = \{ 0 \} \times \mathbb{R} \ne \mathbb{R}^2 = \partial (\iota_A + \iota_B)(0) . $$
Giả thiết của @thm:cvsd-sum-rule không được thỏa mãn: $\iota_A$ hữu hạn và liên tục chỉ trên $\operatorname{int} A$, và tập này không gặp $B$, còn $\iota_B$ hữu hạn và liên tục chỉ trên $\operatorname{int} B$, và tập này không gặp $A$.
:::

::: figure fig:cvsd-sum-fails {fig=c17-cvsd-sum-fails width=0.8}
Tập $A$ phía trên parabol $t = s^2$ và nửa mặt phẳng $B$ phía dưới trục $t = 0$ chỉ gặp nhau tại $0$. Cả hai nón pháp tuyến tại $0$ đều nằm trên trục đứng (các mũi tên), nên tổng của chúng không chứa vectơ $(1, 0)$, một vectơ pháp tuyến của $A \cap B = \{ 0 \}$.
:::

@sec:cvsd-epsilon khắc phục ví dụ này bằng các dưới gradient xấp xỉ.

::: check chk:cvsd-calculus
1. Tìm $\partial f(0)$ với $f(x) = \lvert x_1 \rvert + \lvert x_2 \rvert$ trên $\mathbb{R}^2$ bằng quy tắc tổng.
2. Cho $A(x_1, x_2) = x_1 - x_2$ và $f(t) = \lvert t \rvert$. Tìm $\partial (f \circ A)(1, 1)$ bằng quy tắc dây chuyền.
3. Tìm $\partial f(1)$ với $f(t) = \max(t, t^2)$ trên $\mathbb{R}$.
:::
