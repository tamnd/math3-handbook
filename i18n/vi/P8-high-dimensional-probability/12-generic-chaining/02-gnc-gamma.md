---
title: "Dãy chấp nhận được"
source: content/P8-high-dimensional-probability/12-generic-chaining/02-gnc-gamma.md
source_hash: "f5de6357"
translator: agent
reviewed_by: ""
---

Cho $T$ là một tập khác rỗng có một khoảng cách $d$, như trong Chương 10. Với một tập hữu hạn $V \subseteq T$, ta viết $d(t, V) = \min_{s \in V} d(s, t)$.

::: definition def:gnc-gamma (Dãy chấp nhận được và $\gamma_2$) {lean="none: một liên kết mới, dự định cho chương này"}
Một **dãy chấp nhận được** của $T$ là một dãy $T_0 \subseteq T_1 \subseteq T_2 \subseteq \cdots$ các tập con của $T$ với
$$ \lvert T_0 \rvert = 1 , \qquad 1 \le \lvert T_n \rvert \le 2^{2^n} \quad (n \ge 1) . $$
**Phiếm hàm $\gamma_2$** của $T$ là số
$$ \gamma_2(T, d) = \inf \, \sup_{t \in T} \, \sum_{n=0}^\infty 2^{n/2} d(t, T_n) \in [0, \infty] , $$ {#eq:gnc-gamma}
trong đó cận dưới đúng lấy trên mọi dãy chấp nhận được của $T$.
:::

Chỉ số $2$ ứng với đuôi $e^{-u^2}$. Vì $2^{2^n} \cdot 2^{2^n} = 2^{2^{n+1}}$, mức $n + 1$ có đủ chỗ cho mọi cặp của mức $n$, và việc dời chỉ số đi $1$ chỉ tốn nhân tử $\sqrt2$. @fig:gnc-sequence cho thấy các tập đầu tiên của một miền có một phần mỏng.

::: figure fig:gnc-sequence {fig=p8-gnc-sequence width=1.0 panels=3}
Các tập $T_0$, $T_1$ và $T_2$ của một dãy chấp nhận được cho một miền trong mặt phẳng, lần lượt có $1$, $4$ và $16$ điểm. Mỗi đoạn thẳng nối một điểm nhỏ của miền với điểm gần nhất của tập. Hình chỉ vẽ một số điểm của miền.
:::

Nếu $T_0 = \{t_0\}$ thì số hạng $n = 0$ của tổng là $d(t, t_0)$. Khoảng cách giữa hai điểm không vượt quá tổng các khoảng cách từ hai điểm đó đến $t_0$, nên
$$ \Delta(T) \le 2 \, \gamma_2(T, d) . $$ {#eq:gnc-diameter}
Nếu mọi khoảng cách bằng $0$ thì $\gamma_2(T, d) = 0$.

## Cận trên

::: theorem thm:gnc-upper (Cận từ phương pháp xâu chuỗi tổng quát) {lean="none: cần chuẩn dưới Gauss, và Mathlib không có chuẩn này"}
Cho $(X_t)_{t \in T}$ có gia số dưới Gauss đối với $d$ với hằng số $K$. Khi đó
$$ \mathbb{E} \sup_{s, t \in T} \lvert X_s - X_t \rvert \le 7 K \, \gamma_2(T, d) . $$ {#eq:gnc-upper-pairs}
Nếu quá trình là quy tâm thì
$$ \mathbb{E} \sup_{t \in T} X_t \le 3.5 \, K \, \gamma_2(T, d) . $$ {#eq:gnc-upper}
Nếu @eq:chn-exponential đúng thì có thể thay $K$ bằng $\sqrt2$ trong cả hai cận.
:::

Với $T$ vô hạn, cận trên đúng trong @eq:gnc-upper-pairs theo quy tắc @eq:chn-sup-finite: vế trái là cận trên đúng của các kỳ vọng trên mọi tập con hữu hạn của $T$. Với một quá trình khả li, đó là kỳ vọng của cận trên đúng.

Ý tưởng: mức $n$ có nhiều nhất $2^{(3/2) 2^n}$ mắt xích, và nhân tử $2^{n/2}$ trong ngưỡng thắng được số này với mọi $n$, với cùng một nhân tử chung $u$.

::: proof
Ta có thể giả sử $\gamma_2(T, d) < \infty$. Lấy một dãy chấp nhận được với $S = \sup_t \sum_n 2^{n/2} d(t, T_n) < \infty$. Với $t \in T$, cho $\pi_n(t)$ là một điểm của $T_n$ có $d(t, \pi_n(t)) = d(t, T_n)$. Vậy $\pi_0(t) = t_0$ với mọi $t$.

*Biến cố tốt.* Cho $u > 0$. Một mắt xích của mức $n \ge 1$ là một cặp $(v, w) \in T_n \times T_{n-1}$. Có nhiều nhất $2^{2^n} \cdot 2^{2^{n-1}} = 2^{(3/2) 2^n}$ cặp như vậy. Theo @thm:sgv-equivalence
$$ \mathbb{P}\big( \lvert X_v - X_w \rvert > u K 2^{n/2} d(v, w) \big) \le 2 e^{-u^2 2^n} . $$
Với $d(v, w) = 0$, bất đẳng thức này đúng vì $X_v = X_w$ hầu chắc chắn. Vậy xác suất để một trong các bất đẳng thức này sai với một mắt xích nào đó của một mức nào đó không vượt quá
$$ G(u) = 2 \sum_{n=1}^\infty 2^{(3/2) 2^n} e^{-u^2 2^n} = 2 \sum_{n=1}^\infty \exp\Big( - 2^n \big( u^2 - \tfrac32 \log 2 \big) \Big) . $$ {#eq:gnc-failure}

*Một điểm.* Giả sử không có mắt xích nào vi phạm. Với $t \in T$ và $m \ge 1$
$$ \lvert X_{\pi_m(t)} - X_{t_0} \rvert \le \sum_{n=1}^m \lvert X_{\pi_n(t)} - X_{\pi_{n-1}(t)} \rvert \le u K \sum_{n=1}^m 2^{n/2} \big( d(t, T_n) + d(t, T_{n-1}) \big) \le (1 + \sqrt2) \, u K S , $$ {#eq:gnc-chain}
vì $2^{n/2} = \sqrt2 \cdot 2^{(n-1)/2}$. Vế phải không phụ thuộc vào $t$ hay $m$.

*Giới hạn.* Vì $d(t, T_m) \le 2^{-m/2} S$, ta có $\mathbb{P}( \lvert X_t - X_{\pi_m(t)} \rvert > 2^{-m/4} K S ) \le 2 \exp(-2^{m/2})$. Theo @thm:borel-cantelli-first, $X_{\pi_m(t)} \to X_t$ hầu chắc chắn, với mỗi $t$ cố định.

*Kỳ vọng.* Cho $F \subseteq T$ hữu hạn và $Z = \max_{t \in F} \lvert X_t - X_{t_0} \rvert$. Theo hai bước vừa rồi, $\mathbb{P}(Z > (1 + \sqrt2) u K S) \le \min(1, G(u))$. Tính tích phân bằng số, ta được
$$ \mathbb{E} Z \le (1 + \sqrt2) K S \int_0^\infty \min(1, G(u)) \, du < 3.4 \, K S . $$
Với $s, t \in F$, ta có $\lvert X_s - X_t \rvert \le 2Z$. Trong trường hợp quy tâm, $\mathbb{E} \max_F X_t = \mathbb{E} \max_F (X_t - X_{t_0}) \le \mathbb{E} Z$. Lấy cận trên đúng theo $F$, rồi lấy cận dưới đúng trên các dãy chấp nhận được.

Nếu @eq:chn-exponential đúng thì cận Chernoff cho các đuôi trong chứng minh với $\sqrt2$ thay cho $K$.
:::

Với các điểm của @ex:gnc-first-points, định lý cho $\mathbb{E} \max_k X_k \le 3.5 \cdot \sqrt2 \cdot 5.8 < 29$ với mọi $n$. Cận hợp của @prop:chn-gap cho $2.1$.

Giống như trong @thm:chn-tails, một độ lệch lớn chỉ tốn đường kính.

::: corollary cor:gnc-tail (Đuôi và mômen cấp hai) {lean="none: dựa trên thm:gnc-upper"}
Cho $(X_t)_{t \in T}$ là một quá trình khả li có gia số dưới Gauss đối với $d$ với hằng số $K$, và cho $\gamma_2(T, d) < \infty$ và $Y = \sup_{s, t} \lvert X_s - X_t \rvert$. Với mỗi $u \ge 0$, ngoại trừ một biến cố có xác suất không vượt quá $2 e^{-u^2}$, ta có
$$ Y \le 9 K \big( \gamma_2(T, d) + u \, \Delta(T) \big) . $$ {#eq:gnc-tail}
Hơn nữa, $( \mathbb{E} Y^2 )^{1/2} \le 40 K \, \gamma_2(T, d)$.
:::

Các mắt xích của những mức đầu tiên, có $2^n < u^2$, được thay bằng một mắt xích xuất phát từ $t_0$ (@exr:gnc-tail).

## So sánh với tích phân entropy

::: proposition prop:gnc-dudley ($\gamma_2$ bị chặn bởi tích phân entropy) {lean="none: một liên kết sẽ cần các số phủ với hình cầu mở"}
Với mọi tập khác rỗng $T$ có một khoảng cách $d$
$$ \gamma_2(T, d) \le 9 \int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon . $$
:::

Chứng minh là @exr:gnc-dudley. Vậy @thm:gnc-upper chứa @thm:chn-dudley, sai khác một hằng số. Theo @ex:gnc-first-points, chiều ngược lại không đúng.

::: example ex:gnc-equal ($N$ điểm có khoảng cách bằng nhau)
Cho $T$ có $N \ge 2$ điểm, và cho mọi khoảng cách giữa hai điểm khác nhau bằng $a$. Tích phân entropy bằng $a \sqrt{\log N}$. Ở mức $0$, và ở mỗi mức sau có $2^{2^n} < N$, có một điểm cách $T_n$ một khoảng $a$. Vậy $\gamma_2(T, d)$ bằng $a$ nhân với tổng của $2^{n/2}$ trên các mức này, và tích này có cỡ $a \sqrt{\log N}$ (@exr:gnc-equal). Với $a = \sqrt2$, quá trình Gauss có các khoảng cách này là $g_1, \ldots, g_N$. Với $N = 1000$, tích phân entropy bằng $3.72$, còn $\gamma_2(T, d) = 10.24$ và $\mathbb{E} \max_i g_i = 3.24$.
:::

::: example ex:gnc-tree (Một cây có các lá ở độ sâu khác nhau)
Cho $h \ge 1$. Một cây có các nút trong $v_0, \ldots, v_h$, và $v_{k+1}$ là một nút con của $v_k$. Ngoài ra, $v_k$ có $2^{2^k}$ lá là nút con, và $v_h$ có thêm một lá $x$. Cho $T$ là tập mọi lá. Khoảng cách giữa hai lá là $2^{-k/2}$ nếu hai đường đi từ gốc đến hai lá đó tách nhau tại $v_k$.

Cho $T_0 = \{x\}$, và với $n \ge 1$, cho $T_n$ chứa $x$ và các lá của $v_0, \ldots, v_{n-1}$. Khi đó $\lvert T_n \rvert \le 1 + 2^{2^0} + \cdots + 2^{2^{n-1}} \le 2^{2^n}$. Một lá của $v_k$ có khoảng cách $2^{-k/2}$ đến $x$, và thuộc $T_n$ với $n > k$. Vậy tổng của lá này là $\sum_{n \le k} 2^{n/2} \, 2^{-k/2} < 3.42$. Do đó $\gamma_2(T, d) < 3.42$ với mọi $h$. Theo @eq:gnc-diameter, số này ít nhất là $\frac12$, nên không có dãy nào tốt hơn quá $7$ lần. Tích phân entropy tăng theo $h$: với $2^{-k/2} < \varepsilon \le 2^{-(k-1)/2}$, mỗi lá của $v_{k-1}$ cần một hình cầu riêng. Vậy mỗi $k \le h$ góp ít nhất $\sqrt{\log 2} \, (1 - 2^{-1/2}) = 0.24$.
:::

@fig:gnc-two-sums cho thấy các số $2^{n/2} d(t, T_n)$ của ví dụ này. Cận theo entropy cộng các giá trị lớn nhất của các cột. Phương pháp xâu chuỗi tổng quát lấy tổng hàng lớn nhất.

::: figure fig:gnc-two-sums {fig=p8-gnc-two-sums width=0.8}
Các số $2^{n/2} d(t, T_n)$ của một lá $t$ của $v_k$ trong @ex:gnc-tree với $h = 3$. Bên dưới bảng là giá trị lớn nhất của mỗi cột, với tổng bằng $4$. Bên phải là các tổng hàng, và tổng lớn nhất là $2.56$.
:::

## Phân hoạch

Cận dưới trong Mục 12.5 cắt $T$ thành các tập ngày càng nhỏ. Với cách làm này, dạng sau đây thuận tiện hơn. Một *dãy phân hoạch chấp nhận được* của $T$ là một dãy $\mathcal{A}_0, \mathcal{A}_1, \ldots$ các phân hoạch của $T$ với $\mathcal{A}_0 = \{T\}$ và $\lvert \mathcal{A}_n \rvert \le 2^{2^n}$, sao cho mỗi phần của $\mathcal{A}_{n+1}$ nằm trong một phần của $\mathcal{A}_n$. Ta viết $A_n(t)$ cho phần của $\mathcal{A}_n$ chứa $t$.

::: proposition prop:gnc-partitions (Điểm và phân hoạch) {lean="none: có thể có một liên kết sau liên kết của def:gnc-gamma"}
Có một hằng số tuyệt đối $C$ với
$$ \gamma_2(T, d) \le \inf \, \sup_{t \in T} \, \sum_{n=0}^\infty 2^{n/2} \Delta(A_n(t)) \le C \, \gamma_2(T, d) , $$ {#eq:gnc-partitions}
trong đó cận dưới đúng lấy trên mọi dãy phân hoạch chấp nhận được của $T$.
:::

Để có bất đẳng thức bên trái, ta chọn một điểm trong mỗi phần. Một phần của $\mathcal{A}_n$ với điểm được chọn $s$ bị cắt thành các phần của $\mathcal{A}_{n+1}$, và phần chứa $s$ vẫn giữ điểm $s$. Vậy các tập điểm được chọn tăng dần, và $d(t, T_n) \le \Delta(A_n(t))$. Bất đẳng thức bên phải là @exr:gnc-partitions.

::: check chk:gnc-gamma
1. Hãy tìm $\gamma_2(T, d)$ của ba điểm $0, 1, 3$ trên đường thẳng.
2. Trong chứng minh của @thm:gnc-upper, điều kiện $\lvert T_n \rvert \le 2^{2^n}$ được dùng ở đâu? Bước nào không còn đúng với $\lvert T_n \rvert \le 2^{4^n}$?
:::
