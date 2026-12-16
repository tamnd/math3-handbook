---
title: "Liên hệ: độ dài cung như biến phân"
source: content/N3-real-analysis/12-bounded-variation/08-bv-link-n2.md
source_hash: "ac9a36ca"
translator: agent
reviewed_by: ""
---

Mục này so sánh biến phân toàn phần với độ dài cung của các đường cong trong N2. Các chương sau không phụ thuộc vào nó.

## Độ dài cung và biến phân {#sec:bv-arc-length link=N2}

N2 định nghĩa [[arc-length]] của một đường cong $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ là cận trên đúng của độ dài $\ell(\boldsymbol{\gamma}, P) = \sum_i \lVert \boldsymbol{\gamma}(x_i) - \boldsymbol{\gamma}(x_{i-1}) \rVert$ của các đường gấp khúc nội tiếp, và gọi đường cong là [[rectifiable-curve]] nếu cận trên đúng này hữu hạn (@def:arc-length, @eq:cur-polygon-length, @fig:cur-inscribed-polygons). Với $n = 1$, độ dài của một đường gấp khúc là tổng @eq:bv-variation-sum, nên độ dài cung của một hàm số thực là biến phân toàn phần của nó. Trong $\mathbb{R}^n$, độ dài của một cạnh nằm giữa thay đổi lớn nhất của một tọa độ và tổng các thay đổi của các tọa độ (@fig:bv-arc-length):
$$ \max_j |\Delta \gamma_{j, i}| \le \lVert \Delta \boldsymbol{\gamma}_i \rVert \le \sum_{j = 1}^{n} |\Delta \gamma_{j, i}| . $$
Lấy tổng theo $i$ và lấy cận trên đúng theo $P$. Ta được
$$ \max_j V_a^b(\gamma_j) \le L(\boldsymbol{\gamma}) \le \sum_{j = 1}^{n} V_a^b(\gamma_j) . $$ {#eq:bv-arc-length}
Vậy một đường cong khả trường khi và chỉ khi mỗi tọa độ của nó có biến phân bị chặn.

::: figure fig:bv-arc-length {fig=n3-bv-arc-length width=0.8}
Một đường cong trong mặt phẳng với một đường gấp khúc nội tiếp. Một cạnh của đường gấp khúc được vẽ cùng với thay đổi theo phương ngang $|\Delta \gamma_1|$ và thay đổi theo phương đứng $|\Delta \gamma_2|$ của nó. Cạnh đó dài ít nhất bằng mỗi thay đổi và dài nhiều nhất bằng tổng của chúng.
:::

Các kết quả của N2 về độ dài cung là các kết quả của chương này cho đường cong. Tính cộng tính của độ dài (@prop:cur-length-additive) là @prop:bv-additive. Tích phân của tốc độ với một đường cong $C^1$ (@thm:arc-length-integral) là @eq:bv-variation-integral, chính là trường hợp $n = 1$ của nó. Hàm độ dài cung $t \mapsto L(\boldsymbol{\gamma}|_{[a, t]})$ là hàm biến phân của @def:bv-variation-function, và nó liên tục tại những chỗ $\boldsymbol{\gamma}$ liên tục, như trong @prop:bv-variation-continuous.

Đồ thị của một hàm $f$ là đường cong $t \mapsto (t, f(t))$. Tọa độ thứ nhất của nó tăng, nên theo @eq:bv-arc-length, đồ thị có độ dài hữu hạn khi và chỉ khi $f$ có biến phân bị chặn. Đồ thị của $x \sin(1/x)$ trên $[0, 1]$ trong @ex:bv-xsin là một đường cong liên tục có độ dài vô hạn.
