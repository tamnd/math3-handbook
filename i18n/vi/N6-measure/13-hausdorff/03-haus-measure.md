---
title: "Độ đo Hausdorff"
source: content/N6-measure/13-hausdorff/03-haus-measure.md
source_hash: "8906f76b"
translator: agent
reviewed_by: ""
---

Cho $\delta > 0$. Một δ-phủ của một tập $E \subseteq X$ là một họ hữu hạn hoặc đếm được các tập $U_j$ với $E \subseteq \bigcup_j U_j$ và $\operatorname{diam} U_j \le \delta$ với mỗi $j$.

::: definition def:haus-measure (Độ đo Hausdorff)
Cho $s \ge 0$ và $E \subseteq X$. Với $\delta > 0$ đặt
$$ \mathcal{H}^s_\delta(E) = \inf \Big\{ \sum_j (\operatorname{diam} U_j)^s : \{U_j\} \text{ là một } \delta\text{-phủ của } E \Big\} , $$
trong đó chỉ các $U_j$ khác rỗng được tính, $(\operatorname{diam} U)^0 = 1$ với $U$ khác rỗng, và $\inf \varnothing = \infty$. **Độ đo Hausdorff** $s$ chiều của $E$ là
$$ \mathcal{H}^s(E) = \lim_{\delta \to 0} \mathcal{H}^s_\delta(E) = \sup_{\delta > 0} \mathcal{H}^s_\delta(E) . $$
:::

Một $\delta$ nhỏ hơn cho phép ít phủ hơn, nên $\mathcal{H}^s_\delta(E)$ tăng khi $\delta$ giảm, và giới hạn tồn tại trong $[0, \infty]$. Ta không dùng hằng số nào trước tổng, như [@falconer2014] và Mathlib. Một số sách nhân với một hằng số để $\mathcal{H}^n$ là độ đo Lebesgue trên $\mathbb{R}^n$. @prop:haus-lebesgue-line chặn hằng số này; giá trị chính xác của nó cần bất đẳng thức đẳng kính, mà ta phát biểu không chứng minh.

Vì sao $\delta$ phải dần tới $0$? Một tập lớn có thể cắt ngang qua các chỗ uốn của một đường cong, như trong @fig:haus-delta. Các tập nhỏ phải đi theo mọi chỗ uốn, nên các tổng tăng dần tới độ dài.

::: figure fig:haus-delta {fig=n6-haus-delta width=0.95}
Đồ thị của $g(x) = 0.25 \sin 3x + 0.08 \sin 11x$ trên $[0, 3]$, có độ dài khoảng $3.737$. Trái: đường cong được cắt thành các mảnh có đường kính không quá $\delta = 0.5$, từ trái sang phải, mỗi mảnh dài nhất có thể. Phải: tổng các đường kính của các mảnh như vậy theo $\delta$, từ $\delta = 1$ tới $\delta = 0.01$. Nó là một cận trên của $\mathcal{H}^1_\delta$ của đường cong. Nó tăng, với một chỗ trũng nhỏ, từ $3.04$ tới $3.736$, gần độ dài (nét đứt).
:::

::: theorem thm:haus-properties (Các độ đo Hausdorff là độ đo Borel)
Cho $X$ là một không gian mêtric và $s \ge 0$.

1. Với mỗi $\delta > 0$, $\mathcal{H}^s_\delta$ là một độ đo ngoài trên $X$, và $\mathcal{H}^s$ cũng vậy.
2. $\mathcal{H}^s$ là một độ đo ngoài mêtric. Vậy nó là một độ đo trên các tập Borel của $X$.
3. Các giá trị của $\mathcal{H}^s_\delta$ và $\mathcal{H}^s$ không đổi nếu chỉ cho phép các tập đóng $U_j$.
:::

::: proof
(1) Họ rỗng phủ $\varnothing$, và một phủ của $B$ phủ mỗi $A \subseteq B$. Cho $E = \bigcup_i E_i$ và $\varepsilon > 0$. Lấy một δ-phủ của mỗi $E_i$ có tổng không quá $\mathcal{H}^s_\delta(E_i) + \varepsilon 2^{-i}$. Gộp lại chúng lập thành một δ-phủ của $E$, nên $\mathcal{H}^s_\delta(E) \le \sum_i \mathcal{H}^s_\delta(E_i) + \varepsilon \le \sum_i \mathcal{H}^s(E_i) + \varepsilon$. Cho $\varepsilon \to 0$, rồi $\delta \to 0$.

(2) Cho $\operatorname{dist}(A, B) > \delta$. Một tập có đường kính không quá $\delta$ không thể cắt cả $A$ lẫn $B$. Vậy mỗi δ-phủ của $A \cup B$ tách thành một δ-phủ của $A$ và một δ-phủ của $B$, và $\mathcal{H}^s_\delta(A \cup B) \ge \mathcal{H}^s_\delta(A) + \mathcal{H}^s_\delta(B)$. Cho $\delta \to 0$, và dùng @thm:haus-metric-borel.

(3) Bao đóng $\overline{U}$ của một tập có cùng đường kính với $U$.
:::

Với $s = 1$ trong mặt phẳng, $\mathcal{H}^1$ là độ đo tuyến tính của @exr:omeas-caratheodory-linear. Các độ đo ngoài $\mathcal{H}^s_\delta$ không nhất thiết cộng tính trên các tập xa nhau (@exr:haus-delta-not-metric), nên trong (2) cần lấy giới hạn.

::: proposition prop:haus-counting
$\mathcal{H}^0(E)$ là số điểm của $E$ nếu $E$ hữu hạn, và bằng $\infty$ nếu $E$ vô hạn.
:::

::: proof
$\mathcal{H}^0_\delta(E)$ là số nhỏ nhất các tập có đường kính không quá $\delta$ phủ được $E$. Nếu $E$ có $k$ điểm và $\delta$ nhỏ hơn khoảng cách nhỏ nhất giữa hai điểm của nó, thì mỗi tập như vậy chứa nhiều nhất một điểm. Vậy $\mathcal{H}^0_\delta(E) = k$, với $k$ điểm làm phủ. Một tập vô hạn $E$ có các tập con gồm $k$ điểm với mọi $k$, nên $\mathcal{H}^0(E) \ge k$ với mọi $k$.
:::

Một ánh xạ $f$ từ $E \subseteq X$ vào một không gian mêtric $Y$ là Lipschitz với hằng số $L > 0$ nếu $d(f(x), f(y)) \le L \, d(x, y)$ với mọi $x, y \in E$. Nó là một phép đẳng cự nếu $d(f(x), f(y)) = d(x, y)$, và là một phép đồng dạng với tỉ số $r > 0$ nếu $d(f(x), f(y)) = r \, d(x, y)$.

::: proposition prop:haus-lipschitz
Cho $f : E \to Y$ là Lipschitz với hằng số $L$ và $s \ge 0$. Khi đó $\mathcal{H}^s(f(E)) \le L^s \, \mathcal{H}^s(E)$. Nếu $f$ là một phép đẳng cự, thì $\mathcal{H}^s(f(E)) = \mathcal{H}^s(E)$.
:::

::: proof
Nếu $\{U_j\}$ là một δ-phủ của $E$, thì các tập $f(U_j \cap E)$ lập thành một $L\delta$-phủ của $f(E)$ với $\operatorname{diam} f(U_j \cap E) \le L \operatorname{diam} U_j$. Vậy $\mathcal{H}^s_{L\delta}(f(E)) \le L^s \sum_j (\operatorname{diam} U_j)^s$, do đó $\mathcal{H}^s_{L\delta}(f(E)) \le L^s \mathcal{H}^s_\delta(E)$. Cho $\delta \to 0$. Một phép đẳng cự có ánh xạ ngược $f(E) \to E$ cũng là một phép đẳng cự, và nó cho bất đẳng thức kia.
:::

::: proposition prop:haus-scaling
Nếu $f : E \to Y$ là một phép đồng dạng với tỉ số $r$, thì $\mathcal{H}^s(f(E)) = r^s \, \mathcal{H}^s(E)$. Đặc biệt $\mathcal{H}^s(rE + x) = r^s \, \mathcal{H}^s(E)$ với $E \subseteq \mathbb{R}^n$, $r > 0$ và $x \in \mathbb{R}^n$.
:::

::: proof
Dùng @prop:haus-lipschitz cho $f$ với $L = r$, và cho ánh xạ ngược của nó với $L = 1/r$.
:::

Bây giờ ta so sánh $\mathcal{H}^n$ với độ đo Lebesgue $m_n$. Đặt $\alpha_n = \pi^{n/2}/\Gamma(\frac n2 + 1)$ là thể tích của hình cầu đơn vị trong $\mathbb{R}^n$ ($\Gamma$ là hàm gamma của Euler), nên $\alpha_1 = 2$ và $\alpha_2 = \pi$.

::: proposition prop:haus-lebesgue-line
1. Trên $\mathbb{R}$, $\mathcal{H}^1(E) = m^*(E)$ với mọi tập $E$.
2. Trên $\mathbb{R}^n$ với khoảng cách Euclid, $\mathcal{H}^n = \kappa_n m_n$ trên các tập Borel, với một hằng số $\kappa_n = \mathcal{H}^n((0, 1]^n)$ thỏa $1 \le \kappa_n \le n^{n/2}$.
:::

::: proof
(1) Một tập $U \subseteq \mathbb{R}$ nằm trong một khoảng có độ dài $\operatorname{diam} U$, nên $m^*(U) \le \operatorname{diam} U$. Với mỗi δ-phủ của $E$, $m^*(E) \le \sum_j m^*(U_j) \le \sum_j \operatorname{diam} U_j$, nên $m^*(E) \le \mathcal{H}^1_\delta(E)$. Ngược lại, lấy các khoảng mở $I_k$ phủ $E$ với $\sum_k \ell(I_k) \le m^*(E) + \varepsilon$ (@eq:omeas-outer). Cắt mỗi $I_k$ thành hữu hạn khoảng có độ dài không quá $\delta$. Chúng lập thành một δ-phủ có cùng tổng, nên $\mathcal{H}^1_\delta(E) \le m^*(E) + \varepsilon$.

(2) Các phép tịnh tiến là phép đẳng cự, nên $\mathcal{H}^n$ là một độ đo Borel bất biến qua phép tịnh tiến theo @thm:haus-properties và @prop:haus-lipschitz. Đặt $Q = (0, 1]^n$. Cắt $Q$ thành $k^n$ khối lập phương có cạnh $1/k$ và đường kính $\sqrt n/k$. Điều này cho $\mathcal{H}^n_{\sqrt n/k}(Q) \le k^n (\sqrt n/k)^n = n^{n/2}$, nên $\kappa_n \le n^{n/2}$. Một tập $U$ có đường kính $d$ nằm trong một khối lập phương đóng có cạnh $d$, nên $m_n^*(U) \le d^n$. Với mỗi phủ của $Q$, $1 = m_n(Q) \le \sum_j (\operatorname{diam} U_j)^n$, nên $\kappa_n \ge 1$. Bây giờ @thm:omeas-translation-unique cho $\mathcal{H}^n = \kappa_n m_n$.
:::

Hằng số chính xác là $\kappa_n = 2^n/\alpha_n$, nên $\kappa_1 = 1$ và $\kappa_2 = 4/\pi \approx 1.273$. Ta phát biểu điều này không chứng minh. Một nửa suy ra từ bất đẳng thức đẳng kính, mà ta cũng phát biểu không chứng minh [@mattila1995, Chapter 4]: một tập Borel $U \subseteq \mathbb{R}^n$ có $m_n(U) \le \alpha_n (\operatorname{diam} U/2)^n$, thể tích của một hình cầu có cùng đường kính. Với một phủ bằng các tập đóng $U_j$, nó cho $\sum_j (\operatorname{diam} U_j)^n \ge \frac{2^n}{\alpha_n} \sum_j m_n(U_j)$, nên $\kappa_n \ge 2^n/\alpha_n$. Nửa kia cần một định lý phủ thuộc loại đã chứng minh ở Chương 10. Các sách muốn có $\mathcal{H}^n = m_n$ trên $\mathbb{R}^n$ nhân @def:haus-measure với $\alpha_n/2^n$, như [@mattila1995].

Hằng số phụ thuộc vào khoảng cách. Với $d_\infty(x, y) = \max_i |x_i - y_i|$ trên $\mathbb{R}^n$, một tập có đường kính $t$ vẫn nằm trong một khối lập phương có cạnh $t$, và một khối lập phương có cạnh $1/k$ có đường kính $1/k$. Khi đó chứng minh của (2) cho $1 \le \kappa_n \le 1$, nên $\mathcal{H}^n = m_n$ một cách chính xác. Đây là trường hợp mà Mathlib chứng minh (xem phần ghi chú).

::: example ex:haus-segment
Một đoạn thẳng $S$ có độ dài $\ell$ trong $\mathbb{R}^n$ là ảnh của $[0, \ell]$ qua một phép đẳng cự. Theo @prop:haus-lipschitz và @prop:haus-lebesgue-line, $\mathcal{H}^1(S) = m([0, \ell]) = \ell$.
:::

::: check chk:haus-measure
1. Tìm $\mathcal{H}^0(\{0, \frac12, 1\})$ và $\mathcal{H}^1(\{0, \frac12, 1\})$.
2. Tìm $\mathcal{H}^1$ của biên của hình vuông đơn vị trong $\mathbb{R}^2$.
3. Với khoảng cách Euclid, tìm $\mathcal{H}^2$ của hình tròn đơn vị, dùng $\kappa_2 = 4/\pi$.
:::
