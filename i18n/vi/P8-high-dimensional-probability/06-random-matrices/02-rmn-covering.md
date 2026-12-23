---
title: "Đếm bằng các hình cầu"
source: content/P8-high-dimensional-probability/06-random-matrices/02-rmn-covering.md
source_hash: "fe3a299e"
translator: agent
reviewed_by: ""
---

Một [[epsilon-net|$\varepsilon$-lưới]] của một tập $T$ trong một không gian mêtric là một tập sao cho các hình cầu mở bán kính $\varepsilon$ có tâm tại các điểm của tập phủ $T$. Các điểm của lưới có thể nằm ngoài $T$ (N3, @def:cpt-epsilon-net). Trong chương này, ta cần các lưới nằm trong $T$, và ta đếm số điểm của chúng.

::: definition def:rmn-covering (Số phủ và số xếp) {lean="none: Metric.coveringNumber và Metric.packingNumber của Mathlib dùng các hình cầu đóng"}
Cho $T$ là một tập con khác rỗng của một không gian mêtric với khoảng cách $d$, và cho $\varepsilon > 0$.

1. **Số phủ** $N(T, d, \varepsilon)$ là số nhỏ nhất các điểm của $T$ sao cho mỗi điểm của $T$ cách một trong các điểm này một khoảng nhỏ hơn $\varepsilon$.
2. **Số xếp** $P(T, d, \varepsilon)$ là cận trên đúng của số phần tử của các tập hữu hạn gồm những điểm của $T$ đôi một cách nhau ít nhất là $\varepsilon$.

Mỗi số này bằng $\infty$ nếu không có cận hữu hạn. Ta bỏ $d$ trong ký hiệu nếu $d$ là khoảng cách Euclid.
:::

::: proposition prop:rmn-packing (Phủ và xếp) {lean="none: Mathlib có kết quả này cho các hình cầu đóng, với tên Metric.coveringNumber_le_packingNumber"}
Với mọi $\varepsilon > 0$
$$ P(T, d, 2 \varepsilon) \le N(T, d, \varepsilon) \le P(T, d, \varepsilon) . $$ {#eq:rmn-packing}
:::

Bất đẳng thức thứ nhất đúng vì, nếu các điểm của một tập đôi một cách nhau ít nhất là $2 \varepsilon$, thì mỗi hình cầu của lưới chứa nhiều nhất một điểm của tập đó. Với bất đẳng thức thứ hai, xét một tập gồm các điểm đôi một cách nhau ít nhất là $\varepsilon$ mà ta không thể thêm điểm nào vào nữa. Một tập như vậy là một lưới. @exr:rmn-packing yêu cầu bạn trình bày chi tiết. Trong Mathlib, các hình cầu của một lưới là hình cầu đóng, và các điểm của một cách xếp có các khoảng cách lớn hơn $\varepsilon$ [@mathlib2026]. Với cả hai thay đổi này, @eq:rmn-packing vẫn đúng.

Trong $\mathbb{R}^n$, ta dùng thể tích để chặn cả hai số. @fig:rmn-net cho thấy lý do của cận trên: quanh các điểm của một cách xếp có các hình cầu rời nhau với bán kính bằng một nửa.

::: figure fig:rmn-net {fig=p8-rmn-net width=0.85 panels=2}
Một tập gồm $12$ điểm của hình tròn đơn vị, đôi một cách nhau ít nhất là $\varepsilon = 0.5$. Ta không thể thêm điểm nào vào tập này. (a) Các hình tròn bán kính $\varepsilon$ quanh các điểm này phủ hình tròn đơn vị. Hình tròn đơn vị được vẽ bằng nét đậm. (b) Các hình tròn bán kính $\varepsilon/2$ rời nhau. Chúng nằm trong hình tròn bán kính $1 + \varepsilon/2$, được vẽ bằng nét đứt.
:::

::: proposition prop:rmn-volume (Lưới của hình cầu và của mặt cầu) {lean="none: một liên kết cần có một chứng minh từ MeasureTheory.Measure.addHaar_ball"}
Cho $B$ là hình cầu đơn vị đóng của $\mathbb{R}^n$ và cho $\varepsilon > 0$.

1. Với mọi tập khác rỗng $T \subseteq B$, do đó cả với $T = B$ và $T = S^{n-1}$,
$$ N(T, \varepsilon) \le P(T, \varepsilon) \le \Big( 1 + \frac2\varepsilon \Big)^n . $$ {#eq:rmn-volume}
2. $N(B, \varepsilon) \ge \varepsilon^{-n}$.
:::

::: proof
Gọi $v$ là thể tích của $B$. Khi đó một hình cầu bán kính $r$ có thể tích $r^n v$. Cho $x_1, \ldots, x_k \in T$ là các điểm đôi một cách nhau ít nhất là $\varepsilon$. Các hình cầu mở bán kính $\varepsilon/2$ quanh các điểm này rời nhau và nằm trong hình cầu bán kính $1 + \varepsilon/2$ quanh $0$. Vậy $k (\varepsilon/2)^n v \le (1 + \varepsilon/2)^n v$, và đây là phần 1. Nếu $k$ hình cầu bán kính $\varepsilon$ phủ $B$ thì $k \varepsilon^n v \ge v$, và đây là phần 2.
:::

Đối với hình cầu $B$, hai cận sai khác nhau nhân tử $(2 + \varepsilon)^n$. @fig:rmn-volume vẽ hai cận này với $n = 2$.

::: figure fig:rmn-volume {fig=p8-rmn-volume width=0.72}
Các cận của @prop:rmn-volume cho hình tròn đơn vị: phía trên là $(1 + 2/\varepsilon)^2$, phía dưới là $\varepsilon^{-2}$. Mỗi chấm là số phần tử của một tập được chọn theo cách tham lam, gồm các điểm đôi một cách nhau ít nhất là $\varepsilon$. Cả hai trục dùng thang lôgarit.
:::

Vậy $\log N(B, \varepsilon)$ có cỡ $n \log(1/\varepsilon)$ khi $\varepsilon \le \frac12$. Với $\varepsilon = \frac14$, mặt cầu có một lưới gồm không quá $9^n$ điểm, và lưới này đủ dùng cho cả chương.

Phép đếm này cũng dùng được cho hình lập phương $\{-1, 1\}^n$ hoặc $\{0, 1\}^n$ với khoảng cách Hamming $d_H$, tức là số vị trí mà tại đó hai điểm khác nhau. Một hình cầu đóng bán kính $r$ có $V(n, r) = \sum_{j \le r} \binom nj$ điểm.

::: example ex:rmn-cube (Mười dấu)
Đặt $n = 10$, và xét các tập gồm những điểm đôi một cách nhau ít nhất là $3$. Lấy một tập như vậy có nhiều điểm nhất. Các hình cầu đóng bán kính $2$ quanh các điểm của tập này phủ hình lập phương, nên $P(\{-1, 1\}^{10}, d_H, 3) \ge 1024/V(10, 2) = 1024/56 > 18$. Các hình cầu đóng bán kính $1$ rời nhau, nên số điểm không vượt quá $1024/V(10, 1) = 1024/11 < 94$. Vậy số xếp này nằm giữa $19$ và $93$.
:::

Cận dưới là của Gilbert [@gilbert1952]. @exr:rmn-cube tìm những tập gồm các điểm đôi một cách nhau ít nhất là $n/4$, với số điểm tăng theo hàm mũ của $n$.

::: check chk:rmn-covering
1. Tìm $N(T, d, \varepsilon)$ và $P(T, d, \varepsilon)$ cho một tập $T$ gồm $k$ điểm có mọi khoảng cách bằng $1$. Hãy phân biệt $\varepsilon \le 1$ và $\varepsilon > 1$.
2. Với $\varepsilon = \frac14$, @prop:rmn-volume cho phép một lưới của $S^{99}$ có tối đa bao nhiêu điểm? Hãy viết số này dưới dạng một lũy thừa của $10$.
3. Bất đẳng thức $N(T, \varepsilon) \le N(B, \varepsilon)$ có đúng với mọi $T \subseteq B$ không? Hãy thử với hai đầu mút của một đường kính.
:::
