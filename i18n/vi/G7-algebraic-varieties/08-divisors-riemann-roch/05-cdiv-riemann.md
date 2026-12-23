---
title: "Định lý Riemann"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/05-cdiv-riemann.md
source_hash: "a2ac5eae"
translator: agent
reviewed_by: ""
---

## Độ hụt của một ước

Theo @prop:cdiv-bound, $l(D)$ nhiều nhất là $\deg D + 1$ nếu $\deg D \ge -1$. Nó có thể nhỏ hơn bao nhiêu? Ta đặt
$$ s(D) = \deg D + 1 - l(D) . $$ {#eq:cdiv-defect}
Trên $y^2 = h(x)$ với $\deg h = 2m + 1$ và $\operatorname{char} k \ne 2$, @eq:cdiv-hyperelliptic-count cho $s(nO) = m$ với mọi $n$ đủ lớn. Với $m = 1$ và $n = 0, 1, 2, 3$ các giá trị là $0, 1, 1, 1$. Định lý Riemann nói rằng trên mỗi đường cong độ hụt bị chặn bởi một số chung cho mọi ước.

::: lemma lem:cdiv-defect (Ba quy tắc) {lean="none: the rules for s(D) = deg D + 1 - l(D) need the finiteness of l(D), which Mathlib does not have for the spaces L(D) of the Lean files"}
1. Ta có $s(0) = 0$.
2. Nếu $D \sim E$ thì $s(D) = s(E)$.
3. Nếu $D \le E$ thì $s(D) \le s(E)$.
:::

::: proof
Quy tắc 1 là $l(0) = 1$. Các ước tương đương có cùng bậc và cùng $l$. Với quy tắc 3, ta đi từ $D$ đến $E$ bằng cách mỗi lần thêm một điểm. Trong mỗi bước bậc tăng thêm $1$, và $l$ tăng nhiều nhất $1$ (@lem:cdiv-one-step).
:::

::: theorem thm:cdiv-riemann (Định lý Riemann) {lean="none: Mathlib has no finiteness of l(D) and no bound by the degree, which Riemann's theorem needs"}
Cho $C$ là một đường cong xạ ảnh trơn.

1. Có một số nguyên nhỏ nhất $g \ge 0$ sao cho $l(D) \ge \deg D + 1 - g$ với mọi ước $D$ trên $C$.
2. Có một số nguyên $N$ sao cho $l(D) = \deg D + 1 - g$ với mọi ước $D$ có $\deg D \ge N$.
:::

::: proof
*Bước 1. Một họ các ước.* Cho $x \in k(C)$ là một hàm khác hằng, và đặt $n = [k(C) : k(x)]$. Cho $P$ là ước các cực điểm của $x$, tức là $P = x^*[\infty]$. Ước này có bậc $n$ (@cor:cdiv-degree-zero). Chọn một cơ sở $w_1, \dots, w_n$ của $k(C)$ trên $k(x)$. Nếu $w_j$ có một cực điểm tại một điểm $p$ với $x(p) = a \ne \infty$ thì ta nhân $w_j$ với một lũy thừa của $x - a$ và khử được cực điểm này. Nhân tử $x - a$ chỉ có cực điểm tại các điểm của $P$. Sau hữu hạn bước, mọi $w_j$ chỉ có cực điểm tại các điểm của $P$, và các $w_j$ vẫn là một cơ sở. Vậy có $m_0 \ge 0$ sao cho $w_j \in L(m_0P)$ với mọi $j$. Với $m \ge m_0$ không gian $L(mP)$ chứa các hàm
$$ x^iw_j \qquad \text{với } 0 \le i \le m - m_0 , \ 1 \le j \le n . $$ {#eq:cdiv-riemann-basis}
Chúng độc lập tuyến tính trên $k$. Vậy $l(mP) \ge n(m - m_0 + 1)$, và
$$ s(mP) \le nm + 1 - n(m - m_0 + 1) = n(m_0 - 1) + 1 . $$ {#eq:cdiv-riemann-bound}
Vế phải không phụ thuộc vào $m$. Ta gọi nó là $c$. Theo quy tắc 3, $s(mP) \le c$ đúng với mọi $m \ge 0$.

*Bước 2. Mọi ước.* Cho $D$ là một ước bất kỳ. Cho $h$ là tích của các nhân tử $(x - x(p))^{n_p(D)}$ lấy trên mọi điểm $p$ với $n_p(D) > 0$ và $x(p) \ne \infty$. Tại một điểm như thế, $\operatorname{ord}_p h \ge n_p(D)$. Tại các điểm khác với $x \ne \infty$ ta có $\operatorname{ord}_p h \ge 0 \ge n_p(D)$. Vậy $D - \operatorname{div} h$ chỉ có hệ số dương tại các điểm của $P$, và $D - \operatorname{div} h \le mP$ với một $m$ nào đó. Theo các quy tắc 2 và 3, $s(D) = s(D - \operatorname{div} h) \le s(mP) \le c$.

*Bước 3. Số $g$.* Các số nguyên $s(D)$ bị chặn từ phía trên, nên chúng có một giá trị lớn nhất $g$. Theo quy tắc 1, $g \ge s(0) = 0$. Đây là số nhỏ nhất trong phần 1.

*Bước 4. Đẳng thức.* Cho $D_0$ là một ước với $s(D_0) = g$, và đặt $N = \deg D_0 + g$. Nếu $\deg D \ge N$ thì phần 1 cho $l(D - D_0) \ge \deg D - \deg D_0 + 1 - g \ge 1$. Vậy có một hàm khác không $f \in L(D - D_0)$, và $D_0 \le D + \operatorname{div} f$. Theo các quy tắc, $g = s(D_0) \le s(D + \operatorname{div} f) = s(D) \le g$. Do đó $s(D) = g$.
:::

::: definition def:cdiv-genus (Giống)
Số $g$ trong @thm:cdiv-riemann là **giống của đường cong xạ ảnh trơn** $C$. Ta cũng viết $g(C)$.
:::

::: lean def:cdiv-genus
:::

Vậy giống là số chiều mà đường cong mất đi so với đường thẳng, với các ước có bậc lớn. Giống được xác định bởi trường $k(C)$ trên $k$, vì các điểm và các cấp cũng được xác định như vậy (@prop:cdiv-points). Các đường cong đẳng cấu có cùng giống. Ở đây không dùng tọa độ và cũng không dùng tôpô.

## Tính giống

Để tìm $g$, chỉ cần biết $l(D_n)$ với một dãy các ước $D_n$ có bậc tiến ra vô cùng: theo phần 2 của định lý, $g = \deg D_n + 1 - l(D_n)$ với mọi $n$ đủ lớn.

::: example ex:cdiv-genus (Các đường cong $y^2 = h(x)$)
1. Trên đường thẳng ta có $l(n[\infty]) = n + 1$ với $n \ge 0$. Vậy $\mathbb{P}^1$ có giống $0$.
2. Cho $\operatorname{char} k \ne 2$, và cho $C$ là mô hình trơn của $y^2 = h(x)$, trong đó $h$ có bậc $2m + 1$ và chỉ có nghiệm đơn. Theo @eq:cdiv-hyperelliptic-count đường cong này có giống $m$. Vậy đường bậc ba $y^2 = x^3 - x$ có giống $1$. Đường cong $y^2 = x^5 - 1$ có giống $2$ nếu $\operatorname{char} k \ne 2, 5$. Mọi số $m \ge 0$ là giống của một đường cong nào đó.
:::

Trong @fig:cdiv-ell ta so sánh các số $l(nO)$ với hai cận.

::: figure fig:cdiv-ell {fig=g7-cdiv-ell width=0.95}
Các số $l(nO)$ cho đường thẳng và cho $y^2 = h(x)$ có giống $1$, $2$ và $3$. Đường nét đứt phía trên là $n + 1$, và đường phía dưới là $n + 1 - g$. Từ $n = 2g - 1$ trở đi, các điểm nằm trên đường phía dưới.
:::

Nếu $n < g$ thì cận dưới $n + 1 - g$ không dương, và nó không nói lên điều gì. Số $N$ trong phần 2 của định lý không được cho tường minh. Trong Mục 8.7 ta sẽ thấy rằng $N = 2g - 1$ luôn đủ.

::: check chk:cdiv-riemann
1. Cho $D$ là một ước bậc $5$ trên một đường cong giống $2$. Những giá trị nào của $l(D)$ được @thm:cdiv-riemann và @prop:cdiv-bound cho phép?
2. Chứng tỏ rằng trên một đường cong giống $g$, mọi ước $D$ với $\deg D \ge g$ đều tương đương tuyến tính với một ước hữu hiệu.
3. Xét các đường cong $y^2 = x^7 - x$ và $y^2 = x^5 - x$ trên $\mathbb{C}$: các trường hàm của chúng có đẳng cấu trên $\mathbb{C}$ không?
:::
