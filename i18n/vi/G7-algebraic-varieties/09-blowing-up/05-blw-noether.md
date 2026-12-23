---
title: "Các điểm vô cùng gần"
source: content/G7-algebraic-varieties/09-blowing-up/05-blw-noether.md
source_hash: "e3399e58"
translator: agent
reviewed_by: ""
---

## Các điểm nằm trên một điểm

::: definition def:blw-near (Các điểm vô cùng gần) {lean="none: Mathlib has no blow-ups of surfaces at points with their exceptional curves, so infinitely near points have no statement there"}
Cho $p$ là một điểm trơn của một mặt $S$. Một **điểm vô cùng gần** của $p$ là một điểm $q_n$, $n \ge 1$, ở cuối một xích $q_0 = p, q_1, \dots, q_n$. Ở đây $S_0 = S$, mặt $S_{i + 1}$ là phép nổ $S_i$ tại $q_i$, và $q_{i + 1}$ là một điểm của đường cong ngoại lệ của phép nổ này.
:::

Cho $F$ là một dạng khác không, có thể có nhân tử bội. Ta mang phương trình của $F$ đi dọc theo xích. Trong các tọa độ với $q_i$ là gốc, ta chia cho lũy thừa của $x$ hoặc của $y$, như trong @eq:blw-strict. *Bội* $m_q(F)$ tại một điểm vô cùng gần $q$ là bội tại đó của biến đổi ngặt cuối cùng. Ta nói rằng $q$ *thuộc* $F$ nếu $m_q(F) \ge 1$. Theo @prop:blw-strict, $m_{q_1}(F) \le m_p(F)$, nên các bội không tăng dọc theo một xích.

## Công thức Noether

Theo @prop:bzt-multiplicities, $i_p(F, G)$ ít nhất là $m_p(F)m_p(G)$. Các điểm vô cùng gần cho chính xác phần chênh lệch.

::: theorem thm:blw-noether (Công thức Noether) {lean="none: Mathlib has no infinitely near points and no Bezout's theorem, so Noether's formula has no statement there"}
Cho $F$ và $G$ là các dạng khác không trong $k[x, y, z]$, và cho $p \in \mathbb{P}^2$ là một điểm mà chúng không có thành phần chung nào đi qua. Khi đó
$$ i_p(F, G) = \sum_q m_q(F)\,m_q(G) , $$ {#eq:blw-noether}
trong đó $q$ chạy qua $p$ và các điểm vô cùng gần của nó. Chỉ có hữu hạn số hạng khác $0$.
:::

::: proof
Cho $p$ là gốc tọa độ của một mặt phẳng afin, gọi $f, g$ là các phương trình và $m, m'$ là bội của chúng tại $p$. Nếu $m = 0$ thì $p$ và các điểm vô cùng gần của nó không thuộc $F$, và cả hai vế bằng $0$. Điều tương tự đúng với $m' = 0$. Cho $m, m' \ge 1$. Ta có thể giả sử rằng $x = 0$ không phải là tiếp tuyến của $f$, và dùng @lem:blw-ring, bổ đề này cho phép có nhân tử bội. Vì $f$ và $g$ không có nhân tử chung đi qua $p$, lớp của $g$ không phải là ước của không trong $\mathcal{O} = R/(f)$. Trong $\mathcal{O}_1$ ta có $g = x^{m'}g_1$ theo @eq:blw-strict. Phép nhân với $x$ là đơn ánh trên $\mathcal{O}_1$, nên
$$ i_p(f, g) = \dim \mathcal{O}_1/g\mathcal{O}_1 = \dim \mathcal{O}_1/x^{m'}\mathcal{O}_1 + \dim \mathcal{O}_1/g_1\mathcal{O}_1 . $$
Số hạng thứ nhất là $m'm$ theo phần 3 của bổ đề. Số hạng thứ hai là tổng các số $\dim \mathcal{O}_q/g_1\mathcal{O}_q = i_q(f_1, g_1)$, lấy trên các điểm $q$ nằm trên $p$. Do đó
$$ i_p(f, g) = mm' + \sum_{q \in E}i_q(f_1, g_1) . $$ {#eq:blw-noether-step}
Vì $mm' \ge 1$, mọi số $i_q(f_1, g_1)$ đều nhỏ hơn $i_p(f, g)$. Vậy $f_1$ và $g_1$ không có nhân tử chung đi qua $q$, và chỉ có hữu hạn số trong các số này khác $0$. Định lý suy ra bằng quy nạp theo $i_p(f, g)$.
:::

Nói riêng, $i_p(F, G) = m_p(F)m_p(G)$ khi và chỉ khi không có điểm nào của $E$ thuộc cả hai biến đổi ngặt. Theo @prop:blw-strict điều này nghĩa là $F$ và $G$ không có tiếp tuyến chung tại $p$. Hai đường cong trơn tại $p$ có $n$ điểm chung trong một xích, kể cả $p$, khi và chỉ khi $i_p(F, G) = n$.

::: example ex:blw-two-cusps (Hai điểm lùi)
Cho $\operatorname{char} k \ne 2$. Hai đường cong có điểm lùi $y^2 = x^3$ và $y^2 = 2x^3$ có số giao $6$ tại gốc tọa độ, vì $(y^2 - x^3, y^2 - 2x^3) = (y^2, x^3)$. Các bội cho thấy số này đến từ đâu (@fig:blw-noether). Tại gốc tọa độ ta có $2 \cdot 2$. Trong bản đồ $y = xy_1$ các biến đổi ngặt là hai parabol $x = y_1^2$ và $2x = y_1^2$. Chúng tiếp xúc với $E$ và với nhau tại một điểm $q_1$, và ở đó cả hai có bội $1$. Ta nổ $q_1$ với $x = x_1y_1$ và được các đường thẳng $y_1 = x_1$ và $y_1 = 2x_1$. Chúng cắt nhau tại thêm một điểm chung $q_2$ và có các hướng khác nhau ở đó. Vậy $6 = 2 \cdot 2 + 1 \cdot 1 + 1 \cdot 1$.
:::

::: figure fig:blw-noether {fig=g7-blw-noether width=0.95}
Hai đường cong có điểm lùi của @ex:blw-two-cusps, các biến đổi ngặt của chúng sau một phép nổ, và sau hai phép nổ. Các số là tích các bội tại các điểm chung $p$, $q_1$ và $q_2$. Các đường nét đậm là các đường cong ngoại lệ: một đường trong hình thứ hai, và cả hai trục trong hình cuối.
:::

::: check chk:blw-noether
1. Tìm các điểm vô cùng gần chung của đường cong có điểm lùi $y^2 = x^3$ và đường thẳng $y = 0$, rồi kiểm tra @eq:blw-noether.
2. Hai đường cong $y = x^2$ và $y = x^2 + x^5$ cắt nhau tại gốc tọa độ. Theo nghĩa của mục này, chúng có bao nhiêu điểm chung?
3. Cho $F$ và $G$ có các điểm bội $m$ thường tại $p$ với cùng $m$ tiếp tuyến, và cho $i_p(F, G)$ hữu hạn. Chứng tỏ rằng $i_p(F, G) \ge m^2 + m$.
:::
