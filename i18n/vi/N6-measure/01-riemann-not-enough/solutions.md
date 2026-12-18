---
title: Lời giải
source: content/N6-measure/01-riemann-not-enough/solutions.md
source_hash: "2f2bd25c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:riem-limits
1. Sau $r_8 = \frac15$ là $r_9 = \frac25$, $r_{10} = \frac35$, $r_{11} = \frac45$, $r_{12} = \frac16$, $r_{13} = \frac56$.
2. Giới hạn bằng $0$ trên $[0, 1)$ và bằng $1$ tại $1$, là một hàm khả tích Riemann với tích phân $0 = \lim \frac{1}{n+1}$. Sự hội tụ không đều, vì $\sup_{[0, 1)} x^n = 1$ với mọi $n$.
3. $S_1 = [0, \frac38] \cup [\frac58, 1]$, và hai đoạn dốc $[\frac38, \frac12]$ và $[\frac12, \frac58]$ mỗi đoạn thêm một tam giác có diện tích $\frac12 \cdot \frac18 = \frac1{16}$. Vậy $d_1(g_1, \varphi_1) = \frac18$.
:::

::: answer chk:riem-n3
1. Khoảng $(0, \frac1{200})$ chứa $\frac1n$ với $n > 200$. Phủ mỗi điểm trong $200$ điểm còn lại bằng một khoảng có độ dài $\frac1{50000}$. Tổng là $0.005 + 0.004 < 0.01$.
2. Có. Đó là các số $k / 10^n$, một tập đếm được, nên @prop:riem-rationals-null áp dụng được.
3. Tích phân bằng $0$. Hàm Thomae liên tục tại các số vô tỉ, nên nó khả tích Riemann theo @thm:leb-criterion, và các tổng dưới của nó bằng $0$ vì mỗi mảnh đều chứa số vô tỉ.
:::

::: answer chk:riem-slicing
1. $E_1 = \{0 \le f < 2\} = [1, 2) \cup [3, 4]$ và $E_2 = \{2 \le f < 4\} = [0, 1) \cup [2, 3)$, mỗi tập có độ dài $2$. Tổng dưới là $0 \cdot 2 + 2 \cdot 2 = 4$ và tổng trên là $2 \cdot 2 + 4 \cdot 2 = 12$, kẹp tích phân $7$.
2. $E_1 = [0, \frac12)$, $E_2 = [\frac12, 1]$, $E_3 = \emptyset$. Tổng dưới là $0 \cdot \frac12 + \frac12 \cdot \frac12 + 1 \cdot 0 = \frac14$. Ở vế phải của @eq:riem-layer-cake, $\frac12 |\{f \ge \frac12\}| + \frac12 |\{f \ge 1\}| = \frac14 + 0$.
3. Không: với $f(x) = x$ tập $\{f \ge 0\} = [0, \infty)$ không mở. Nó đóng, vì là phần bù của tập mở $\{f < t\}$.
:::

::: answer chk:riem-length
1. $[0, 1]$ là hợp rời của $[0, 1] \setminus \mathbb{Q}$ và tập đếm được $\mathbb{Q} \cap [0, 1]$, nên $m([0, 1] \setminus \mathbb{Q}) = 1 - 0 = 1$. Và $m(\mathbb{Q}) = 0$ theo phần 2 của @prop:riem-wish-consequences.
2. Các tập tăng tới $[0, 1)$, và $m(A_n) = 1 - \frac1n \to 1 = m([0, 1))$.
3. Các khoảng rời nhau, nên L3 và L1 cho $\sum_{n \ge 1} 2^{-n} = 1$.
:::

::: answer chk:riem-vitali
1. $\frac12 - \frac13 = \frac16$ là số hữu tỉ, nên có. $\frac12 - \frac{\sqrt 2}{2}$ là số vô tỉ, nên không.
2. Một tịnh tiến theo $q_n \ne 0$ ra khỏi $[0, 1)$. Nếu lấy theo mod $1$, các bản sao sẽ lấp đầy đúng $[0, 1)$, nhưng L2 nói về các phép tịnh tiến của $\mathbb{R}$, và một phép quay đường tròn dời hai phần của một tập đi những lượng khác nhau. Đường thẳng tránh được bước này.
3. Phép phủ thất bại: với $x \in [0, 1)$, số hữu tỉ $x - v$ nằm trong $(-1, 1)$, không phải lúc nào cũng nằm trong $[-\frac12, \frac12]$, nên mất cận dưới $1$.
:::

::: answer chk:riem-paradoxes
1. $a b^{-1} a \, a^{-1} b a = a b^{-1} b a = a a$, với nghịch đảo $a^{-1} a^{-1}$.
2. $b W(b^{-1})$ là tập các từ không bắt đầu bằng $b$; các từ có độ dài không quá $1$ trong đó là $e$, $a$, $a^{-1}$, $b^{-1}$. Không có từ nào của nó bắt đầu bằng $b$, nên nó không giao $W(b)$.
3. $\{e\}$ không được dùng. Điều đó được phép: @def:riem-paradoxical đòi hỏi các tập con rời nhau của $E$, không đòi hỏi một phân hoạch.
:::

::: answer chk:riem-plan
1. Với $0 < h \le 1$ cửa sổ $[1 - h, 1 + h]$ giao $[0, 1]$ theo $[1 - h, 1]$, nên $A_h f(1) = \frac12$.
2. Giới hạn dưới dấu tích phân: Chương 6. Tính đầy đủ: Chương 8. Hàm Volterra: Chương 10.
3. Có: $\{D > t\}$ là $[0, 1]$ khi $t < 0$, là $\mathbb{Q} \cap [0, 1]$ khi $0 \le t < 1$, và là $\emptyset$ khi $t \ge 1$. Tập ở giữa là một hợp đếm được các điểm, mà các điểm là tập đóng.
:::

::: answer chk:riem-probability
1. Trên đường tròn, các bản sao đã quay của $V$ lấp đầy đúng $[0, 1)$, nên xác suất của chúng cộng lại bằng $1$. Trên đường thẳng các tịnh tiến tràn ra khỏi $[0, 1)$, và chỉ có các cận $1$ và $3$.
2. $\mathbb{P}(X > x)$ bằng $1$ trên $[0, 1)$, $\frac23$ trên $[1, 2)$, $\frac13$ trên $[2, 3)$ và $0$ sau đó, nên tích phân bằng $1 + \frac23 + \frac13 = 2 = \mathbb{E}[X]$.
:::

## Bài tập

::: solution exr:riem-step-sums
1. Tổng Riemann là $3 + 1 + 4 + 1 + 2 = 11$. Với các mức $0, \dots, 5$: $E_1 = \emptyset$, $E_2 = [1, 2) \cup [3, 4)$, $E_3 = [4, 5]$, $E_4 = [0, 1)$, $E_5 = [2, 3)$, nên tổng Lebesgue dưới là $1 \cdot 2 + 2 \cdot 1 + 3 \cdot 1 + 4 \cdot 1 = 11$.
2. $E_1 = \{\varphi < 2.5\}$ có độ dài $3$ và $E_2 = \{2.5 \le \varphi < 5\}$ có độ dài $2$. Các tổng là $0 \cdot 3 + 2.5 \cdot 2 = 5$ và $2.5 \cdot 3 + 5 \cdot 2 = 17.5$, kẹp $11$, và chúng chênh nhau $12.5 = 2.5 \cdot 5$.
:::

::: solution exr:riem-square-slices
Với $t = -1$: $[-1, 2]$, độ dài $3$. Với $t = 0$: $[-1, 0) \cup (0, 2]$, độ dài $3$. Với $t = \frac14$: $[-1, -\frac12) \cup (\frac12, 2]$, độ dài $2$. Với $t = 1$: $(1, 2]$, độ dài $1$, vì $f(-1) = 1$ không lớn hơn $1$. Với $t = 4$: $\emptyset$. Các tập này mở tương đối trong $[-1, 2]$.
:::

::: solution exr:riem-dirichlet-double-limit
1. $|\cos(m! \pi x)| \le 1$, với dấu bằng đúng khi $m! x$ là số nguyên. Vậy giới hạn bằng $1$ nếu $m! x \in \mathbb{Z}$ và bằng $0$ trong trường hợp còn lại.
2. Nếu $x = p/q$, thì $m! x$ là số nguyên với mọi $m \ge q$, nên giới hạn theo $m$ bằng $1$. Nếu $x$ vô tỉ, $m! x$ không bao giờ là số nguyên, và giới hạn bằng $0$.
:::

::: solution exr:riem-monotone-limits
Ánh xạ $x \mapsto \operatorname{dist}(x, S)$ là $1$-Lipschitz, nên $\psi_k$ liên tục, và nó bằng $1$ trên $S$. Với $x \notin S$, $\operatorname{dist}(x, S) > 0$ vì $S$ đóng, và $\psi_k(x) = 0$ khi $k \ge 1/\operatorname{dist}(x, S)$; và $\psi_{k+1} \le \psi_k$. Vậy $\psi_k$ giảm tới $\mathbf 1_S$. Mọi điểm của $S$ là giới hạn của các điểm nằm ngoài $S$, vì $S$ không chứa khoảng nào, nên $\mathbf 1_S$ gián đoạn trên $S$, một tập không có độ đo không (@prop:leb-fat-cantor). Theo @thm:leb-criterion, $\mathbf 1_S$ không khả tích Riemann.
:::

::: solution exr:riem-countable-null
$\sum_{n \ge 1} \varepsilon 2^{-n-1} = \frac{\varepsilon}{2}$, và mỗi điểm $x_n$ nằm trong khoảng của nó, nên một tập đếm được có các phép phủ với tổng độ dài không quá $\varepsilon/2 < \varepsilon$. Với $\varepsilon = \frac1{10}$ các khoảng là $(-0.0125, 0.0125)$, $(0.99375, 1.00625)$, $(0.496875, 0.503125)$, $(0.3317708, 0.3348958)$, $(0.6658854, 0.6674479)$, hai khoảng cuối được làm tròn ra phía ngoài.
:::

::: solution exr:riem-thomae-slices
$T(x) \ge t > 0$ nghĩa là $x = p/q$ với $q \le 1/t$, và có hữu hạn $x$ như vậy trong $[0, 1]$. Vậy $E_1 = \{T < \frac1m\}$ là $[0, 1]$ bỏ đi một tập hữu hạn, có độ dài $1$, và mọi $E_k$ khác đều hữu hạn, có độ dài $0$. Tổng dưới bằng $0$ và tổng trên bằng $\frac1m$, và cả hai đều dần tới $0$.
:::

::: solution exr:riem-finite-unions
1. Nếu $E$ là hợp rời của $I_1, \dots, I_n$, thì $\mathbf 1_E = \sum_j \mathbf 1_{I_j}$ là một hàm bậc thang và $\int \mathbf 1_E = \sum_j |I_j|$, nên $|E| = \int \mathbf 1_E$ chỉ phụ thuộc vào $E$.
2. Với $E$ và $F$ rời nhau, $\mathbf 1_{E \cup F} = \mathbf 1_E + \mathbf 1_F$, và tích phân tuyến tính. Tịnh tiến mỗi $I_j$ theo $x$ giữ nguyên độ dài của nó.
3. Các điểm $r_1, r_2, \dots$ thuộc $\mathcal{E}$, nhưng hợp của chúng $\mathbb{Q} \cap [0, 1]$ thì không: một hợp hữu hạn các khoảng hoặc hữu hạn hoặc chứa một khoảng có độ dài dương, và khoảng đó chứa số vô tỉ.
:::

::: solution exr:riem-compute
Chương trình cho các giá trị sau.

| $m$ | Lebesgue dưới | Lebesgue trên | Riemann trái | Riemann trung điểm |
| --- | --- | --- | --- | --- |
| $10$ | $0.289491$ | $0.389491$ | $0.285$ | $0.3325$ |
| $100$ | $0.328537$ | $0.338537$ | $0.32835$ | $0.333325$ |
| $1000$ | $0.332840$ | $0.333840$ | $0.332834$ | $0.33333325$ |

Theo @eq:riem-layer-cake với $y_j - y_{j-1} = \frac1m$ và $|\{x^2 \ge j/m\}| = 1 - \sqrt{j/m}$, tổng dưới bằng $\frac1m \sum_{j=1}^{m-1} (1 - \sqrt{j/m})$; số hạng $j = m$ bằng $0$. Sai số $\frac13 - L_m$ của nó là $0.0438$, $0.0048$, $0.00049$, gần với $\frac{1}{2m}$, và sai số $\frac{3m - 1}{6m^2}$ của tổng Riemann trái cũng vậy. Tổng trung điểm, với sai số $\frac{1}{12 m^2}$, tốt hơn nhiều. Tổng Lebesgue không đem lại lợi ích gì cho một hàm trơn.
:::

::: solution exr:riem-lean
Hàm chỉ thị của các số hữu tỉ bằng $0$ bên ngoài một tập có độ đo không, nên tích phân của nó bằng $0$. Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.

```lean
import Mathlib

open Set MeasureTheory

theorem countable_null {s : Set ℝ} (hs : s.Countable) : volume s = 0 :=
  hs.measure_zero volume

theorem translate_length (s : Set ℝ) (a : ℝ) :
    volume ((fun x => x + a) ⁻¹' s) = volume s :=
  measure_preimage_add_right volume a s

theorem dirichlet_integral :
    ∫ x in Icc (0 : ℝ) 1, (range ((↑) : ℚ → ℝ)).indicator (fun _ => (1 : ℝ)) x = 0 := by
  have h : volume (range ((↑) : ℚ → ℝ)) = 0 := (countable_range _).measure_zero volume
  apply integral_eq_zero_of_ae
  apply ae_restrict_of_ae
  exact indicator_ae_eq_zero.2 (measure_mono_null inter_subset_left h)
```
:::

::: solution exr:riem-vitali-weaker
Đặt $c = m([0, 1))$. L3 với mọi tập đều rỗng cho $m(\emptyset) \in \{0, \infty\}$, và $m(\emptyset) = \infty$ sẽ cho $m([0, 1)) = \infty$; vậy $m(\emptyset) = 0$, và tính cộng tính hữu hạn và tính đơn điệu suy ra. $[-1, 2)$ là hợp rời của ba tịnh tiến của $[0, 1)$, nên $m([-1, 2)) = 3c$, và chứng minh cho $c \le \sum_n m(V) \le 3c$, không thể xảy ra khi $0 < c < \infty$. Với phần thứ hai, $[0, 1)$ là hợp rời của $n$ tịnh tiến của $[0, \frac1n)$, nên $m([0, \frac1n)) = \frac1n$, và $[a, a + \frac pq)$ là hợp của $p$ tịnh tiến của $[0, \frac1q)$. Một điểm có độ đo $0$, vì vô hạn tịnh tiến của nó nằm trong $[0, 1)$, nên mọi khoảng có hai đầu mút hữu tỉ nhận đúng độ dài của nó.
:::

::: solution exr:riem-not-complete-direct
1. Với $l > k$, $S_l \subseteq S_k$, nên $d_1(\varphi_k, \varphi_l) = |S_k| - |S_l| < 2^{-k-1}$.
2. Trên một khoảng $J$ bị bỏ ở bước $j$, $\varphi_k = 0$ với $k \ge j$, nên $\int_J |g| \le d_1(\varphi_k, g) \to 0$. Cho $g$ liên tục tại $x$, với $|g - g(x)| < \varepsilon$ trên $(x - \delta, x + \delta)$. Vì $S$ không chứa khoảng nào, có một $J$ bị bỏ giao $(x - \delta, x + \delta)$ theo một khoảng $J'$ có độ dài dương, và $(|g(x)| - \varepsilon) |J'| \le \int_{J'} |g| = 0$. Vậy $g(x) = 0$.
3. Theo @thm:leb-criterion $g$ liên tục hầu khắp nơi, nên $|g| = 0$ hầu khắp nơi, và $\int |g| = 0$ theo @prop:leb-ae-zero-integral. Khi đó $d_1(\varphi_k, g) \ge \int \varphi_k - \int |g| = |S_k| \ge \frac12$, mâu thuẫn với $d_1(\varphi_k, g) \to 0$.
:::

::: solution exr:riem-vitali-inner
Với các $q_n$ của @thm:riem-vitali, các tập $A + q_n$ rời nhau, vì chúng nằm trong các tập rời nhau $V + q_n$; chúng thuộc $\mathcal{A}$, và hợp $U$ của chúng cũng vậy, nằm trong $[-1, 2)$. Vì $[-1, 2) \setminus U \in \mathcal{A}$, tính cộng tính cho $\sum_n m(A) = m(U) \le 3$, nên $m(A) = 0$. Nếu $V \in \mathcal{A}$, điều này cho $m(V) = 0$, nên hợp của các $V + q_n$ có độ đo $0$. Nhưng hợp đó chứa $[0, 1)$, và $[0, 1)$ cùng phần còn lại của hợp đều thuộc $\mathcal{A}$, nên độ đo của nó ít nhất là $1$.
:::

::: solution exr:riem-lebesgue-sums-converge
$\mathbf 1_{E_k}$ là một hàm bậc thang, nên $f \mathbf 1_{E_k}$ khả tích Riemann, và $\int_a^b f = \sum_k \int_a^b f \mathbf 1_{E_k}$. Trên $E_k$, $y_{k-1} \le f < y_k$, nên $y_{k-1} |E_k| \le \int_a^b f \mathbf 1_{E_k} \le y_k |E_k|$. Cộng lại ta được hai cận, và hiệu bằng $\sum_k (y_k - y_{k-1}) |E_k| \le \max_k (y_k - y_{k-1}) (b - a)$. Hàm $x \sin(1/x)$, với giá trị $0$ tại $0$, có tập không điểm $\{0\} \cup \{1/(k\pi) : k \ge 1\}$, là một tập vô hạn và không chứa khoảng nào.
:::

::: solution exr:riem-vitali-note
Vitali quay một đoạn thẳng độ dài $1$ như một đường tròn, như trong @fig:riem-vitali-circle. Các phép quay hữu tỉ của tập của ông rời nhau và lấp đầy đoạn thẳng, nên đếm được các độ đo bằng nhau sẽ cộng lại thành độ đo của đoạn thẳng. Ông chỉ cần độ đo này dương và hữu hạn, và L2 trở thành tính bất biến dưới các phép quay.
:::

::: solution exr:riem-lebesgue-problem
Theo @exr:riem-vitali-weaker với $m([0, 1)) = 1$, một khoảng có hai đầu mút hữu tỉ nhận đúng độ dài của nó. Một khoảng với hai đầu mút $a < b$ chứa các khoảng như vậy có độ dài gần $b - a$ và nằm trong những khoảng khác như vậy, nên tính đơn điệu cho độ dài của nó. Lebesgue chỉ giải bài toán cho các tập có độ đo ngoài và độ đo trong bằng nhau, và để ngỏ câu hỏi liệu mọi tập có phải là một tập như thế hay không; @thm:riem-vitali chỉ ra rằng không phải mọi tập đều như vậy.
:::
