---
title: "Cận trên đúng tăng như thế nào"
source: content/P8-high-dimensional-probability/12-generic-chaining/03-gnc-growth.md
source_hash: "d0b18053"
translator: agent
reviewed_by: ""
---

Từ đây về sau, $(X_t)_{t \in T}$ là một quá trình Gauss quy tâm, và $d$ là mêtric chính tắc của quá trình (@def:gcp-canonical-metric). Với một tập khác rỗng $H \subseteq T$, ta viết
$$ F(H) = \mathbb{E} \sup_{t \in H} X_t , $$ {#eq:gnc-functional}
với quy tắc @eq:gcp-sup-finite cho các tập vô hạn. Khi đó $F(\{t\}) = 0$, và $F(H) \le F(H')$ với $H \subseteq H'$. Bất đẳng thức Sudakov chặn dưới $F(T)$ bằng một khoảng cách. Ta cần một dạng cho biết cả những gì xảy ra gần mỗi điểm.

::: example ex:gnc-clusters (Một trăm cụm)
Cho $g_l$ và $g_{l,j}$ là các biến Gauss chuẩn tắc độc lập với $l, j \le 100$. Các biến $X_{l,j} = g_l + 0.1 \, g_{l,j}$ tạo thành $100$ cụm. Với một cụm, $\mathbb{E} \max_j X_{l,j} = 0.1 \cdot 2.51 = 0.25$, và với các tâm, $\mathbb{E} \max_l g_l = 2.51$. Một mẫu cho $\mathbb{E} \max_{l,j} X_{l,j} \approx 2.76$. Đây chính là tổng của hai số trên. Lý do: giá trị lớn nhất của một cụm chỉ khác kỳ vọng của giá trị đó khoảng $0.04$, nên cụm có $g_l$ lớn nhất cũng có gần như trọn phần $0.25$ của cụm.
:::

@fig:gnc-growth cho thấy các điểm và các hình cầu của phát biểu tiếp theo. Như trong Chương 6, $B(t, \rho)$ là hình cầu mở trong $T$.

::: figure fig:gnc-growth {fig=p8-gnc-growth width=0.62}
Một tập $T$ (màu nhạt) với các điểm tách nhau $t_1, \ldots, t_6$. Các đường tròn lớn nét đứt có bán kính $a/2$. Các đường tròn này không gặp nhau, nên khoảng cách giữa các điểm ít nhất là $a$. Các hình tròn nhỏ có bán kính $a/r$, và $H_l$ là một phần khác rỗng bất kỳ của hình tròn quanh $t_l$. Ở đây $r = 6$.
:::

::: proposition prop:gnc-growth (Sự tăng của cận trên đúng) {lean="none: dựa trên thm:gcp-sudakov, và định lý đó chưa có liên kết"}
Có các hằng số tuyệt đối $c > 0$ và $r \ge 2$ với tính chất sau. Cho $N \ge 2$ và $a > 0$, cho $t_1, \ldots, t_N \in T$ thỏa mãn $d(t_l, t_m) \ge a$ với $l \ne m$, và cho $H_l \subseteq B(t_l, a/r)$ là các tập khác rỗng. Khi đó
$$ F\Big( \bigcup_{l \le N} H_l \Big) \ge c \, a \sqrt{\log N} + \min_{l \le N} F(H_l) . $$ {#eq:gnc-growth}
:::

::: proof
Theo @eq:gcp-separated và các dòng tiếp sau công thức đó, có một hằng số tuyệt đối $c_2 > 0$ với $\mathbb{E} \max_{l \le N} X_{t_l} \ge c_2 a \sqrt{\log N}$. Ta có thể lấy $c_2 \le 1$. Ta chứng tỏ @eq:gnc-growth với $r = 2\pi/c_2$ và $c = c_2/2$.

*Các tập hữu hạn.* Cho mọi $H_l$ hữu hạn, và đặt $Y_l = \max_{s \in H_l} (X_s - X_{t_l})$. Khi đó $\mathbb{E} Y_l = F(H_l)$. Với $s \in H_l$, ta có $X_s = X_{t_l} + (X_s - X_{t_l})$, nên
$$ \max_{l} \max_{s \in H_l} X_s = \max_l (X_{t_l} + Y_l) \ge \max_l X_{t_l} + \min_l \mathbb{E} Y_l - \max_l \lvert Y_l - \mathbb{E} Y_l \rvert . $$ {#eq:gnc-growth-split}
Các biến $X_s - X_{t_l}$, $s \in H_l$, là các hàm tuyến tính của một vectơ Gauss chuẩn tắc, và có độ lệch chuẩn nhỏ hơn $a/r$. Vậy $Y_l$ là một hàm Lipschitz của vectơ này với hằng số $a/r$. Áp dụng @eq:cms-gauss-mgf cho $Y_l$ và cho $-Y_l$, ta được $\mathbb{E} e^{\lambda (Y_l - \mathbb{E} Y_l)} \le e^{\sigma^2 \lambda^2 / 2}$ với mọi $\lambda \in \mathbb{R}$, trong đó $\sigma = \frac{\pi a}{2r}$. Áp dụng @prop:sgv-maximum cho $2N$ biến $\pm(Y_l - \mathbb{E} Y_l)$, ta được
$$ \mathbb{E} \max_l \lvert Y_l - \mathbb{E} Y_l \rvert \le \sigma \sqrt{2 \log(2N)} \le 2 \sigma \sqrt{\log N} = \frac{\pi a}{r} \sqrt{\log N} , $$
vì $2N \le N^2$. Lấy kỳ vọng của @eq:gnc-growth-split:
$$ F\Big( \bigcup_l H_l \Big) \ge \Big( c_2 - \frac{\pi}{r} \Big) a \sqrt{\log N} + \min_l F(H_l) = \frac{c_2}{2} \, a \sqrt{\log N} + \min_l F(H_l) . $$

*Các tập tổng quát.* Cho $M < \min_l F(H_l)$. Mỗi $H_l$ có một tập con hữu hạn $H_l'$ với $F(H_l') > M$. Vậy $F(\bigcup_l H_l) \ge c a \sqrt{\log N} + M$. Cho $M$ tăng đến $\min_l F(H_l)$.
:::

Tính bằng số, $\mathbb{E} \max_{l \le N} g_l / \sqrt{\log N}$ nhỏ nhất khi $N = 2$, và từ đó $c_2 = 0.479$ và $r \approx 13$.

Mục 12.4 chỉ dùng @eq:gnc-growth mà không dùng phân phối Gauss, nên ta đặt tên cho tính chất này. Với $N = 2^{2^n}$, căn bậc hai là $\sqrt{\log N} = \sqrt{\log 2} \cdot 2^{n/2}$.

::: definition def:gnc-growth (Điều kiện tăng trưởng) {lean="none: một điều kiện dành cho cuốn sách này, không có trong Mathlib"}
Cho $T$ là một tập có một khoảng cách $d$, và cho $F$ là một ánh xạ từ các tập con khác rỗng của $T$ vào $[0, \infty]$ với $F(H) \le F(H')$ khi $H \subseteq H'$. Phiếm hàm $F$ thỏa mãn **điều kiện tăng trưởng** với các hằng số $c_0 > 0$ và $r \ge 2$ nếu với mọi $n \ge 0$, $a > 0$ và $N = 2^{2^n}$, khẳng định sau đúng. Nếu $t_1, \ldots, t_N \in T$ có $d(t_l, t_m) \ge a$ với $l \ne m$ và nếu các tập $H_l \subseteq B(t_l, a/r)$ khác rỗng thì
$$ F\Big( \bigcup_{l \le N} H_l \Big) \ge c_0 \, a \, 2^{n/2} + \min_{l \le N} F(H_l) . $$ {#eq:gnc-growth-condition}
:::

Theo @prop:gnc-growth, phiếm hàm @eq:gnc-functional thỏa mãn điều kiện tăng trưởng với $c_0 = c \sqrt{\log 2}$ và một hằng số tuyệt đối $r$.

::: check chk:gnc-growth
1. Hãy lấy $H_l = \{t_l\}$ trong @prop:gnc-growth. Ta được định lý nào của Chương 8?
2. Cho $r$ nhỏ đến mức một tập $H$ nằm trong mọi hình cầu $B(t_l, a/r)$, và lấy $H_l = H$ với mọi $l$. Vì sao @eq:gnc-growth không đúng?
:::
