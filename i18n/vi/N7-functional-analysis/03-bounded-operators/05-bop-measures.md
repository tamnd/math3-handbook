---
title: Đối ngẫu của $C(K)$
source: content/N7-functional-analysis/03-bounded-operators/05-bop-measures.md
source_hash: "3f693a6e"
translator: agent
reviewed_by: ""
---

N3, Chương 14 đã hứa rằng N7 mô tả đối ngẫu của $C(K)$ bằng các độ đo. N6 đã làm phần việc này. Với một không gian Hausdorff compact $K$, mọi hàm liên tục đều triệt tiêu tại vô cùng, nên $C(K) = C_0(K)$, và @thm:rmk-dual cho ta đối ngẫu.

Mỗi $f \in C(K)^*$ có dạng $f = \Lambda_\nu$ với đúng một độ đo Radon có dấu $\nu$ trên $K$, trong đó
$$ \Lambda_\nu(u) = \int_K u \, d\nu , \qquad \lVert \Lambda_\nu \rVert = |\nu|(K) . $$
Ở đây $|\nu|$ là biến phân toàn phần của $\nu$ (@def:radn-total-variation). Các độ đo Radon có dấu trên $K$ tạo thành một không gian vectơ, và $|\nu|(K)$ là một chuẩn trên nó. Vậy định lý nói rằng $\nu \mapsto \Lambda_\nu$ là một song ánh tuyến tính lên $C(K)^*$ bảo toàn chuẩn. Như với $c_0$, ta nói rằng đối ngẫu của $C(K)$ là không gian các độ đo Radon có dấu trên $K$ với chuẩn biến phân toàn phần.

Chữ $K$ trong mục này là một không gian compact, không phải toán tử của sợi dây.

## Khối lượng điểm và hàm mật độ

Hai loại độ đo cho phần lớn các ví dụ. Một khối lượng điểm $\delta_c$ cho phép lấy giá trị $u \mapsto u(c)$, có chuẩn $1$. Một hàm mật độ $w \in L^1(K, \mu)$ đối với một độ đo dương $\mu$ cho $u \mapsto \int u \, w \, d\mu$, có chuẩn $\int |w| \, d\mu$ (@prop:radn-density-parts). Một tổng của hai loại này có chuẩn bằng tổng các chuẩn, khi các khối lượng điểm nằm tại các điểm có $\mu$-độ đo $0$, vì khi đó các độ đo kỳ dị lẫn nhau.

::: example ex:bop-two-points (Hiệu của hai giá trị)
Trên $C[0, 1]$, đặt $f(u) = u(0) - u(1)$. Khi đó $f = \Lambda_\nu$ với $\nu = \delta_0 - \delta_1$, và $|\nu| = \delta_0 + \delta_1$. Vậy $\lVert f \rVert = 2$. Chuẩn này đạt được: $u(x) = 1 - 2x$ có $\lVert u \rVert_\infty = 1$ và $f(u) = 2$.
:::

Các phiếm hàm dương còn đơn giản hơn nữa. Nếu $f(u) \ge 0$ với mọi $u \ge 0$, thì độ đo của nó là dương, và $\lVert f \rVert = \nu(K) = f(1)$. Hằng số $1$ đạt chuẩn.

## Hàm có biến phân bị chặn

Trên $[a, b]$ có một dạng cũ hơn của cùng định lý này. Năm 1909, Riesz đã chứng minh rằng mỗi $f \in C[a, b]^*$ là một tích phân Riemann-Stieltjes $f(u) = \int_a^b u \, d\alpha$ với một $\alpha$ có biến phân bị chặn nào đó, với $V_a^b(\alpha) = \lVert f \rVert$ (@thm:bv-riesz, [@riesz1909]). Độ đo và hàm liên hệ với nhau bởi $\alpha(x) = \nu([a, x])$ với $x > a$ và $\alpha(a) = 0$. Vậy $\alpha$ liên tục phải bên trong $(a, b)$. Một bước nhảy của $\alpha$ là một khối lượng điểm của $\nu$, và một đoạn mà $\alpha$ trơn là một hàm mật độ $\alpha'$.

::: example ex:bop-variation (Một bước nhảy và một hệ số góc)
Trên $C[0, 1]$, đặt $f(u) = \int_0^1 u(x) \, dx - u(\frac12)$. Độ đo của nó là $\nu = m - \delta_{1/2}$, trong đó $m$ là độ đo Lebesgue, và hàm của nó là
$$ \alpha(x) = x \ \text{ với } 0 \le x < \tfrac12 , \qquad \alpha(x) = x - 1 \ \text{ với } \tfrac12 \le x \le 1 . $$
@fig:bop-variation vẽ $\alpha$. Biến phân của nó là $\frac12 + 1 + \frac12 = 2$, nên $\lVert f \rVert = 2$. Chuẩn này không đạt được. Nếu $|u| \le 1$ và $f(u) = 2$, thì $u = 1$ hầu khắp nơi và $u(\frac12) = -1$, điều mà không hàm liên tục $u$ nào thỏa mãn. Một hàm liên tục $u$ bằng $1$ trừ trên một khoảng ngắn quanh $\frac12$, nơi nó hạ xuống $-1$, cho các giá trị $f(u)$ gần $2$.
:::

::: figure fig:bop-variation {fig=n7-bop-variation width=0.7}
Hàm $\alpha$ của phiếm hàm $u \mapsto \int_0^1 u - u(\frac12)$ trên $[0, 1]$. Nó tăng với hệ số góc $1$, hàm mật độ của độ đo Lebesgue, và nhảy xuống $1$ tại $x = \frac12$, khối lượng điểm $-\delta_{1/2}$. Biến phân toàn phần của nó là $2$, chuẩn của phiếm hàm.
:::

Một phiếm hàm $u \mapsto \int u \, w \, dm$ với $w \in L^1[0, 1]$ đạt chuẩn của nó đúng khi có một hàm liên tục $u$ với $|u| \le 1$ bằng dấu của $w$ hầu khắp nơi trên tập mà $w \ne 0$. Với $w = \mathbb{1}_{[0, 1/2]} - \mathbb{1}_{(1/2, 1]}$, chuẩn bằng $1$, và một hàm liên tục $u$ với $|u| \le 1$ sẽ phải nhảy từ $1$ xuống $-1$ tại $\frac12$.

Đối ngẫu của $C[0, 1]$ lớn hơn nhiều so với chính $C[0, 1]$. Nó chứa $L^1[0, 1]$ dưới dạng các độ đo có hàm mật độ, và nó chứa mọi khối lượng điểm. Hai khối lượng điểm khác nhau có khoảng cách $\lVert \delta_s - \delta_t \rVert = 2$. Vậy đối ngẫu có một tập không đếm được các điểm cách nhau từng đôi một khoảng $2$, và nó không khả li, mặc dù $C[0, 1]$ khả li. Chương 7 nghiên cứu tôpô yếu-sao trên đối ngẫu này, trong đó $\delta_t \to \delta_s$ khi $t \to s$.

::: check chk:bop-measures
1. Tìm chuẩn của $u \mapsto u(0) + u(\frac12) + u(1)$ trên $C[0, 1]$, và một $u$ đạt chuẩn đó.
2. Tìm chuẩn của $u \mapsto \int_0^1 x \, u(x) \, dx - u(1)$ trên $C[0, 1]$. Chuẩn đó có đạt được không?
3. Cho $f$ là một phiếm hàm dương trên $C[0, 1]$. Vì sao $\lVert f \rVert = f(1)$?
:::
