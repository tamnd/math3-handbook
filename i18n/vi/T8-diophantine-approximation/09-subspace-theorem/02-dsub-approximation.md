---
title: "Xấp xỉ bằng các số hữu tỉ có cùng một mẫu số"
source: content/T8-diophantine-approximation/09-subspace-theorem/02-dsub-approximation.md
source_hash: "a378e14f"
translator: agent
reviewed_by: ""
---

Định lý không gian con trả lời hai câu hỏi của @sec:dgeo-systems cho các số đại số. Định lý Dirichlet về xấp xỉ đồng thời (@thm:dgeo-dirichlet) cho mọi điểm các xấp xỉ có một chất lượng nhất định. Với các điểm đại số, không có gì tốt hơn đáng kể. Trong cả mục này, $\alpha = (\alpha_1, \dots, \alpha_n)$ là một điểm có tọa độ đại số thực, và $\lVert t\rVert$ là khoảng cách từ $t$ đến số nguyên gần nhất.

## Một mẫu số

::: corollary cor:dsub-simultaneous (Xấp xỉ đồng thời) {lean="none: rests on the subspace theorem, which is not in Mathlib"}
Cho $1, \alpha_1, \dots, \alpha_n$ độc lập tuyến tính trên $\mathbb{Q}$, và cho $\delta > 0$. Khi đó chỉ có hữu hạn số nguyên $q \geq 1$ thỏa mãn
$$ q^{1+\delta}\,\lVert q\alpha_1\rVert\cdots\lVert q\alpha_n\rVert < 1 . $$ {#eq:dsub-simultaneous}
:::

::: proof
Gọi $p_i$ là số nguyên gần $q\alpha_i$ nhất, và $x = (q, p_1, \dots, p_n) \in \mathbb{Z}^{n+1}$. Lấy $n + 1$ dạng $L_0(x) = x_0$ và $L_i(x) = \alpha_ix_0 - x_i$ với $1 \leq i \leq n$. Ma trận của chúng là ma trận tam giác với các phần tử đường chéo $1, -1, \dots, -1$, nên chúng độc lập. Với $A = 1 + \max_i\lvert\alpha_i\rvert$, ta có $\lvert p_i\rvert \leq q\lvert\alpha_i\rvert + \frac12$, nên $\lvert x\rvert \leq Aq$, và
$$ \lvert L_0(x)\cdots L_n(x)\rvert = q\,\lVert q\alpha_1\rVert\cdots\lVert q\alpha_n\rVert < q^{-\delta} \leq A^\delta\lvert x\rvert^{-\delta} . $$
Với $\lvert x\rvert > A^2$, vế phải nhỏ hơn $\lvert x\rvert^{-\delta/2}$. Theo @thm:dsub-subspace với $\frac\delta2$, mọi điểm $x$ này nằm trong hữu hạn không gian con thực sự.

Gọi $a_0x_0 + a_1x_1 + \dots + a_nx_n = 0$ là một trong số đó, với các số nguyên $a_i$ không đồng thời bằng $0$. Khi đó $a_0q + \sum a_ip_i = 0$, nên
$$ q\,(a_0 + a_1\alpha_1 + \dots + a_n\alpha_n) = \sum_{i=1}^na_i(q\alpha_i - p_i) . $$
Thừa số ở vế trái khác $0$, vì $1, \alpha_1, \dots, \alpha_n$ độc lập. Vế phải có giá trị tuyệt đối không quá $\frac12\sum\lvert a_i\rvert$. Vậy $q$ bị chặn trong mỗi không gian con, và mỗi $q$ cho một điểm $x$.
:::

Hệ quả này dựa trên @thm:dsub-subspace với $n + 1$ biến. Vậy nó được chứng minh với $n \leq 2$: với $n = 1$ nó là định lý Roth, và với $n = 2$ nó dựa trên @thm:dsub-three. Với $n \geq 3$, nó dựa trên phần được phát biểu mà không chứng minh. Schmidt chứng minh nó vào năm 1970 [@schmidt1970], hai năm trước định lý tổng quát.

Theo ký hiệu của @def:dgeo-exponents, hệ quả nói rằng $\lambda(\alpha) = \frac1n$: nếu mọi $\lVert q\alpha_i\rVert$ nhỏ hơn $q^{-1/n-\delta}$, thì $q\prod\lVert q\alpha_i\rVert < q^{-n\delta}$, tức là @eq:dsub-simultaneous với $n\delta$ thay cho $\delta$. Định lý Dirichlet cho thấy không thể lấy $\delta = 0$: theo @cor:dgeo-infinitely-many, có vô hạn $q$ mà mọi $\lVert q\alpha_i\rVert < q^{-1/n}$, và do đó $q\prod\lVert q\alpha_i\rVert < 1$.

::: example ex:dsub-two-roots (Các số $\sqrt2$ và $\sqrt3$)
Cho $\alpha = (\sqrt2, \sqrt3)$ và $\delta = \frac12$. Một chương trình tìm được $20$ số nguyên $q \leq 2\cdot10^6$ với $q^{3/2}\lVert q\sqrt2\rVert\lVert q\sqrt3\rVert < 1$:
$$ 1, 2, 3, 4, 5, 7, 11, 12, 15, 19, 29, 41, 56, 70, 82, 239, 362, 780, 985, 10864 . $$
Hệ quả nói rằng danh sách này hữu hạn, nhưng nó không cho cận nào của $q$ lớn nhất. Tính đến ngày 2026-12-25, ta không biết $10864$ có phải là số cuối cùng hay không.
:::

## Một dạng tuyến tính

Câu hỏi thứ hai hỏi về các giá trị nhỏ của $q \cdot \alpha = q_1\alpha_1 + \dots + q_n\alpha_n$ tại các điểm nguyên $q$.

::: corollary cor:dsub-linear-form (Các giá trị nhỏ của một dạng tuyến tính) {lean="none: rests on the subspace theorem, which is not in Mathlib"}
Cho $1, \alpha_1, \dots, \alpha_n$ độc lập tuyến tính trên $\mathbb{Q}$, và cho $\delta > 0$. Khi đó chỉ có hữu hạn $q \in \mathbb{Z}^n$, $q \neq 0$, thỏa mãn
$$ \lvert q\rvert^{n+\delta}\,\lVert q \cdot \alpha\rVert < 1 . $$ {#eq:dsub-linear-form}
:::

::: proof
Ta dùng quy nạp theo $n$; với $n = 1$, đây là định lý Roth. Gọi $p$ là số nguyên gần $q \cdot \alpha$ nhất, và $x = (p, q_1, \dots, q_n)$. Các dạng $x_1, \dots, x_n$ và $\alpha_1x_1 + \dots + \alpha_nx_n - x_0$ độc lập, $\lvert x\rvert \leq A\lvert q\rvert$ với $A = 1 + n\max\lvert\alpha_i\rvert$, và tích của chúng không quá $\lvert q\rvert^n\lVert q \cdot \alpha\rVert < A^\delta\lvert x\rvert^{-\delta}$. Như trong chứng minh của @cor:dsub-simultaneous, các $x$ này nằm trong hữu hạn không gian con thực sự $a_0x_0 + \dots + a_nx_n = 0$.

Trong một không gian con như vậy, hãy đánh số lại sao cho $a_n \neq 0$ nếu $a_0 = 0$. Đặt $q' = (q_1, \dots, q_{n-1})$. Nếu $a_0 = 0$, đặt $\beta_i = a_n\alpha_i - a_i\alpha_n$; khi đó $a_n(q \cdot \alpha) = q' \cdot \beta$. Nếu $a_0 \neq 0$, đặt $\gamma_i = a_0\alpha_i + a_i$ và $\beta_i = \gamma_i/\gamma_n$; khi đó $q \cdot \gamma = a_0(q \cdot \alpha - p)$, nên $q_n$ là số nguyên gần $-q' \cdot \beta$ nhất. Trong cả hai trường hợp, $1, \beta_1, \dots, \beta_{n-1}$ độc lập, vì một hệ thức giữa chúng là một hệ thức giữa $1, \alpha_1, \dots, \alpha_n$. Ngoài ra, $q' \neq 0$ khi $\lvert q\rvert$ lớn, $q'$ xác định $q$, và $\lVert q' \cdot \beta\rVert < C\lvert q'\rvert^{-n-\delta}$ với một hằng số $C$. Vậy $\lvert q'\rvert^{n-1+\delta}\lVert q' \cdot \beta\rVert < 1$ với $\lvert q'\rvert > C$, và theo giả thiết quy nạp, chỉ có hữu hạn $q'$ xuất hiện.
:::

Giống như @cor:dsub-simultaneous, hệ quả này được chứng minh với $n \leq 2$. Nó nói rằng $\omega(\alpha) = n$. Với $\alpha = (\sqrt2, \sqrt3)$, nó cho $\lVert q_1\sqrt2 + q_2\sqrt3\rVert > \lvert q\rvert^{-2-\delta}$ với mọi $q$ trừ hữu hạn điểm. Theo nguyên lý chuyển của Khinchin (@thm:dgeo-khinchin-transference), $\omega(\alpha) = n$ khi và chỉ khi $\lambda(\alpha) = \frac1n$. @exr:dsub-two-forms so sánh hai hệ quả với $n = 2$.

::: check chk:dsub-approximation
1. Trong chứng minh của @cor:dsub-simultaneous, vì sao mỗi $q$ chỉ cho một điểm $x$?
2. Giả thiết nào của @cor:dsub-linear-form không đúng với $\alpha = (\sqrt2, \sqrt8)$, và điều gì hỏng?
3. Với $n = 1$, hai hệ quả nói gì?
:::
