---
title: "Dung lượng của biên"
source: content/G26-convex-geometry/05-brunn-minkowski/05-brmk-content.md
source_hash: "b1043f2f"
translator: agent
reviewed_by: ""
---

## Biến phân thứ nhất

Cho $K$ và $L$ là các vật thể lồi. Vật thể $K + sL$ lớn dần khi $s \ge 0$ tăng, và tốc độ tăng của thể tích của nó tại $s = 0$ là một số đo biên của $K$ so với $L$. Khi $L = B$, số đo này là diện tích của biên, như Chương 8 sẽ chứng minh, và @fig:brmk-shell vẽ lớp vỏ $(K + sB) \setminus K$ trong mặt phẳng.

::: figure fig:brmk-shell {fig=g26-brmk-shell width=0.85}
(a) Một ngũ giác $K$ có diện tích $1$ và lớp vỏ $(K + sB) \setminus K$ với $s = 0.12$. Diện tích của lớp vỏ là $p s + \pi s^2$, trong đó $p$ là chu vi. (b) Hình tròn $D$ có diện tích $1$ cùng lớp vỏ có cùng bề rộng. Hình tròn có chu vi nhỏ hơn, $2\sqrt{\pi} \approx 3.545$.
:::

::: theorem thm:brmk-first (Biến phân thứ nhất của thể tích) {lean="none: Mathlib không có bất đẳng thức Brunn-Minkowski"}
Cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$, và cho $K$ có điểm trong.

1. Giới hạn $D(K, L) = \lim_{s \downarrow 0} (\operatorname{vol}(K + sL) - \operatorname{vol}(K))/s$ tồn tại và hữu hạn, và
$$ D(K, L) \ge n \operatorname{vol}(K)^{(n-1)/n} \operatorname{vol}(L)^{1/n} . $$ {#eq:brmk-first}

2. Nếu $L$ cũng có điểm trong, thì dấu bằng xảy ra trong @eq:brmk-first khi và chỉ khi $L = \lambda K + x$ với $\lambda > 0$.
:::

::: proof
Đặt $g(s) = \operatorname{vol}(K + sL)^{1/n}$ với $s \ge 0$. Với $s, s' \ge 0$ và $0 \le t \le 1$, @exr:cbod-dilates áp dụng cho $K$ và cho $L$ cho
$$ (1 - t)(K + sL) + t(K + s'L) = K + ((1 - t)s + ts') L . $$
Vậy dạng 2 của @cor:brmk-measurable nói rằng $g$ lõm trên $[0, \infty)$. Theo @lem:mvt-three-chords, áp dụng cho $-g$, thương $q(s) = (g(s) - g(0))/s$ giảm trên $(0, \infty)$, nên giới hạn $D_g = \lim_{s \downarrow 0} q(s)$ tồn tại trong $(-\infty, \infty]$.

Thương này bị chặn. Một phép tịnh tiến $K$ dời mỗi $K + sL$ theo cùng một vectơ, nên ta có thể giả sử $\rho B \subseteq K$ với $\rho > 0$. Chọn $R$ sao cho $L \subseteq R B$. Khi đó $L \subseteq (R/\rho) K$, và $K + sL \subseteq (1 + sR/\rho) K$ theo @exr:cbod-dilates. Vậy $g(s) \le (1 + sR/\rho) g(0)$ và $q(s) \le R g(0)/\rho$. Dạng 1 và @prop:omeas-dilation cho $g(s) \ge g(0) + s \operatorname{vol}(L)^{1/n}$. Do đó $g(s) \to g(0)$ và
$$ \operatorname{vol}(L)^{1/n} \le D_g \le R g(0)/\rho . $$
Bây giờ $g(s)^n - g(0)^n = (g(s) - g(0)) \sum_{i=0}^{n-1} g(s)^{n-1-i} g(0)^i$. Chia cho $s$ và cho $s \downarrow 0$. Vậy $D(K, L)$ tồn tại và bằng $n g(0)^{n-1} D_g \ge n \operatorname{vol}(K)^{(n-1)/n} \operatorname{vol}(L)^{1/n}$.

Để chứng minh phần 2, chú ý rằng dấu bằng trong @eq:brmk-first nghĩa là $D_g = \operatorname{vol}(L)^{1/n}$. Vì $q$ giảm, $g(1) - g(0) = q(1) \le D_g$. Dạng 1 cho bất đẳng thức ngược lại, nên $\operatorname{vol}(K + L)^{1/n} = \operatorname{vol}(K)^{1/n} + \operatorname{vol}(L)^{1/n}$. Chia cho $2$, ta được dấu bằng trong dạng 2 cho $K$, $L$ và $t = \frac12$, và @thm:brmk-equality cho $L = \lambda K + x$. Ngược lại, với $L = \lambda K + x$, vật thể $K + sL$ là một ảnh tịnh tiến của $(1 + s\lambda) K$. Khi đó $D(K, L) = n \lambda \operatorname{vol}(K)$, và đây là vế phải của @eq:brmk-first.
:::

Trong Chương 6, số $D(K, L)/n$ là thể tích hỗn hợp $V(K, \dots, K, L)$, và @eq:brmk-first trở thành bất đẳng thức thứ nhất của Minkowski cho thể tích hỗn hợp.

## Dung lượng Minkowski

Gọi $\kappa_n = \operatorname{vol}(B)$ là thể tích của hình cầu đơn vị (@thm:volume-ball). Với $K = B$ và $L = B$ ta có $\operatorname{vol}(B + sB) = (1 + s)^n \kappa_n$, nên $D(B, B) = n \kappa_n$. Thương trong @thm:brmk-first có nghĩa với mọi tập compact.

::: definition def:brmk-content (Dung lượng Minkowski) {lean="none: Mathlib không có dung lượng Minkowski"}
Cho $A \subseteq \mathbb{R}^n$ là tập compact. Ta gọi số sau đây là **dung lượng Minkowski** (ngoài) của $A$:
$$ \mathcal{M}(A) = \liminf_{s \downarrow 0} \frac{\operatorname{vol}(A + sB) - \operatorname{vol}(A)}{s} \in [0, \infty] . $$
:::

Với một vật thể lồi có điểm trong, giới hạn dưới này chính là giới hạn $D(K, B)$ của @thm:brmk-first. Với hình vuông $Q = [0, 1]^2$, @eq:cbod-square-disc cho $\operatorname{vol}(Q + sB) - 1 = 4s + \pi s^2$, nên $\mathcal{M}(Q) = 4$, tức là chu vi. Với một đường tròn $S$ bán kính $1$ trong mặt phẳng và $s < 1$, tập $S + sB$ là hình vành khuyên giữa các bán kính $1 - s$ và $1 + s$. Diện tích của nó là $4\pi s$, nên $\mathcal{M}(S) = 4\pi$, gấp đôi độ dài. Một tập có phần trong rỗng được tính từ cả hai phía.

::: proposition prop:brmk-content (Một cận dưới cho dung lượng) {lean="none: Mathlib không có dung lượng Minkowski"}
Mỗi tập compact khác rỗng $A \subseteq \mathbb{R}^n$ thỏa mãn
$$ \mathcal{M}(A) \ge n \kappa_n^{1/n} \operatorname{vol}(A)^{(n-1)/n} , $$
và dấu bằng xảy ra với các hình cầu $A = x + rB$, $r \ge 0$. Khi $n = 1$, lũy thừa $\operatorname{vol}(A)^0$ bằng $1$, kể cả khi $\operatorname{vol}(A) = 0$.
:::

::: proof
Đặt $V = \operatorname{vol}(A)$. Tập $A + sB$ là compact, và $\operatorname{vol}(sB) = s^n \kappa_n$. Vậy @thm:brmk-compact cho $\operatorname{vol}(A + sB)^{1/n} \ge V^{1/n} + s \kappa_n^{1/n}$. Khai triển lũy thừa bậc $n$ bằng định lý nhị thức và giữ lại hai số hạng:
$$ \operatorname{vol}(A + sB) - V \ge \big( V^{1/n} + s \kappa_n^{1/n} \big)^n - V \ge n V^{(n-1)/n} \kappa_n^{1/n} s . $$
Chia cho $s$ và lấy giới hạn dưới. Với $A = x + rB$ ta có $\operatorname{vol}(A + sB) = (r + s)^n \kappa_n$, nên $\mathcal{M}(A) = n r^{n-1} \kappa_n = n \kappa_n^{1/n} (r^n \kappa_n)^{(n-1)/n}$, với quy ước $0^0 = 1$ khi $n = 1$ và $r = 0$.
:::

Vậy trong các tập compact có cùng một thể tích cho trước, hình cầu có dung lượng Minkowski nhỏ nhất. Trong mặt phẳng, cận này là $2\sqrt{\pi \operatorname{vol}(A)}$. Với hình vuông, nó trở thành $4 \ge 2\sqrt{\pi} \approx 3.545$. Chương 8 định nghĩa diện tích mặt của một vật thể lồi và chứng minh bất đẳng thức đẳng chu cùng trường hợp dấu bằng xảy ra của nó. Cận ở trên là dạng của bất đẳng thức đó cho các tập compact.

::: check chk:brmk-content

1. Tính $D(K, L)$ với $K = [0, 1]^2$ và $L = [0, 1] \times \{0\}$, rồi so sánh với @eq:brmk-first.
2. Tìm $\mathcal{M}(A)$ cho tập một điểm $A = \{0\}$ trong $\mathbb{R}^n$, $n \ge 2$, và khi $n = 1$.
3. Tại sao cận dưới của @prop:brmk-content không có ích cho một đoạn thẳng trong mặt phẳng?
:::
