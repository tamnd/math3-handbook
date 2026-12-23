---
title: Biên tự nhiên
source: content/N5-complex-analysis/12-gamma-zeta/03-gz-natural-boundary.md
source_hash: "e26f7e67"
translator: agent
reviewed_by: ""
---

Chuỗi $\sum z^n$ dừng tại $|z| = 1$ vì tổng của nó có một cực điểm tại $1$, và thác triển của nó tới được mọi điểm khác. Một số chuỗi dừng tại mọi điểm của đường tròn. Mục này đưa ra các chuỗi như vậy và cho thấy một trường hợp có thể thác triển qua biên.

## Điểm chính quy và điểm kỳ dị

Cho $f(z) = \sum a_n (z - c)^n$ có bán kính $R$ với $0 < R < \infty$, và đặt $D = D(c, R)$. Một điểm $\zeta$ với $|\zeta - c| = R$ là một *điểm chính quy* của $f$ nếu có một đĩa $E$ quanh $\zeta$ và một hàm chỉnh hình $g$ trên $E$ với $g = f$ trên $E \cap D$. Nếu không, $\zeta$ là một *điểm kỳ dị* của $f$. Các điểm chính quy tạo thành một tập con mở của đường tròn, vì đĩa $E$ cũng dùng được cho các điểm lân cận trên đường tròn.

Ít nhất một điểm của đường tròn là kỳ dị. Nếu mọi điểm đều chính quy, đường tròn sẽ được phủ bởi hữu hạn đĩa $E_k$ với các hàm $g_k$. Hai hàm trong số đó trùng nhau trên $E_k \cap E_l \cap D$, nên chúng trùng nhau trên $E_k \cap E_l$ theo định lý đồng nhất. Cùng với $f$ chúng xác định một hàm chỉnh hình trên một đĩa $D(c, R + \delta)$. Theo @thm:cif-analytic, chuỗi của nó tại $c$, chính là chuỗi của $f$, sẽ hội tụ trên đĩa lớn hơn này, mâu thuẫn với @thm:cps-cauchy-hadamard.

::: definition def:gz-natural-boundary (Biên tự nhiên)
Đường tròn $|z - c| = R$ là **biên tự nhiên** của chuỗi $f$ nếu mọi điểm của đường tròn đều là điểm kỳ dị của $f$. Tổng quát hơn, cho $f$ chỉnh hình trên một miền $U$. Biên của $U$ là biên tự nhiên của $f$ nếu không có điểm biên nào có một đĩa $E$ quanh nó và một hàm chỉnh hình $g$ trên $E$ trùng với $f$ trên một thành phần liên thông của $E \cap U$.
:::

::: lean def:gz-natural-boundary
:::

Nếu đường tròn là biên tự nhiên, không có thác triển nào của $(f, D)$ dọc một đường có thể ra khỏi đĩa đóng. Vậy chuỗi đã cho toàn bộ hàm.

## Một chuỗi có các khoảng trống

::: proposition prop:gz-lacunary (Một chuỗi không thể thác triển) {lean="none: needs the growth of the series on the radii to all roots of unity of order a power of 2; the proof is long"}
Chuỗi $f(z) = \sum_{n \ge 0} z^{2^n}$ có bán kính $1$, và đường tròn đơn vị là biên tự nhiên của nó.
:::

::: proof
Các hệ số là $0$ và $1$, và vô hạn hệ số bằng $1$, nên bán kính là $1$. Cho $w$ là một căn của đơn vị có cấp $2^m$. Với $n \ge m$, $w^{2^n} = 1$, nên với $0 < r < 1$,
$$ f(rw) = \sum_{n < m} (rw)^{2^n} + \sum_{n \ge m} r^{2^n} . $$
Tổng thứ nhất có môđun không quá $m$. Tổng thứ hai ít nhất bằng $\sum_{n = m}^{N} r^{2^n}$ với mỗi $N$, và biểu thức này dần tới $N - m + 1$ khi $r \to 1$. Vậy $|f(rw)| \to \infty$, và $w$ không phải là điểm chính quy: một điểm chính quy có một đĩa $E$ trên đó $g$ bị chặn gần $w$. Các căn của đơn vị có cấp $2^m$, với mọi $m$, trù mật trên đường tròn. Các điểm kỳ dị tạo thành một tập đóng, nên mọi điểm đều kỳ dị.
:::

@fig:gz-natural-boundary cho thấy sự tăng của $|f|$ dọc ba bán kính. Sự tăng này chậm: khoảng một đơn vị cho mỗi lần $\frac{1}{1 - r}$ tăng gấp đôi.

::: figure fig:gz-natural-boundary {fig=n5-gz-natural-boundary width=0.52}
Môđun của $f(z) = \sum z^{2^n}$ dọc các bán kính $rw$, $0 \le r < 1$, tới các căn của đơn vị $w = 1$, $w = i$ (nét đứt) và $w = e^{i\pi/4}$, vẽ theo $\log_{10} \frac{1}{1 - r}$. Tại $r = 1 - 10^{-6}$ môđun bằng $19.60$ với $w = 1$, gần $\log_2 10^6 = 19.93$. Trên mỗi bán kính môđun tăng không bị chặn.
:::

Chứng minh chỉ dùng các khoảng trống lớn giữa các số mũ. Hadamard chứng minh rằng các khoảng trống lớn luôn là đủ [@hadamard1892].

::: theorem thm:gz-gap (Định lý khoảng trống Hadamard) {lean="none: the gap theorem of Hadamard is not in Mathlib; the proof is long"}
Cho $f(z) = \sum_{k \ge 0} a_k z^{n_k}$ có bán kính $1$, trong đó các số mũ thỏa $n_{k+1} \ge \lambda n_k$ với mọi $k$, với một $\lambda > 1$ cố định. Khi đó đường tròn đơn vị là biên tự nhiên của $f$.
:::

Ta không chứng minh định lý này. Các chuỗi $\sum z^{n!}$ và $\sum 2^{-k} z^{3^k}$ thỏa giả thiết của nó. Chuỗi thứ hai hội tụ đều trên đĩa đóng, nên tổng của nó liên tục tới tận đường tròn mà vẫn không có thác triển qua bất kỳ điểm nào. Vậy biên tự nhiên không phải do sự tăng của $f$ gần đường tròn gây ra.

## Phản xạ như một thác triển

Nguyên lý phản xạ Schwarz (@thm:harm-schwarz-reflection) là một công cụ để thác triển qua một biên. Cho $U$ là một miền đối xứng qua $\mathbb{R}$, cho $U^+$ là phần của nó trong nửa mặt phẳng trên, và đặt $I = U \cap \mathbb{R}$. Nếu $f$ chỉnh hình trên $U^+$, liên tục trên $U^+ \cup I$ và thực trên $I$, thì
$$ F(z) = \begin{cases} f(z) , & z \in U^+ \cup I , \\ \overline{f(\bar z)} , & z \in U^- , \end{cases} $$
chỉnh hình trên $U$. Vậy mỗi điểm của $I$ là một điểm chính quy của $f$, và $F$ là thác triển của $f$ qua $I$.

::: check chk:gz-natural-boundary
1. Chứng tỏ rằng điểm $1$ là một điểm kỳ dị của $\sum \frac{z^n}{n^2}$, mặc dù chuỗi hội tụ tuyệt đối trên đĩa đóng.
2. Những điểm nào của đường tròn đơn vị là kỳ dị đối với $\frac{1}{1 + z^2}$?
3. $\sum z^{n^2}$ có thỏa giả thiết của @thm:gz-gap không?
:::
