---
title: Lời giải
source: content/N6-measure/05-lebesgue-integral/solutions.md
source_hash: "6f93ede1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lint-simple
1. Dạng chuẩn là $4 \cdot \mathbf{1}_{[0, 1]} + \mathbf{1}_{(1, 4]}$, với tích phân $4 + 3 = 7$. Với các tập chồng lên nhau, $3 \cdot 1 + 1 \cdot 4 = 7$.
2. Các tích phân là $3$ và $\infty$.
3. Dạng chuẩn có giá trị $0$ trên $\mathbb{R} \setminus [0, 1]$, một tập có độ đo $\infty$. Số hạng $0 \cdot \infty$ phải bằng $0$ để tích phân bằng $1$.
:::

::: answer chk:lint-nonnegative
1. Với $n = 1$ phép cắt tại $1$ có tác dụng: $\varphi_1$ nhận các giá trị $0$, $\frac12$ và $1$ trên $[0, \frac14)$, $[\frac14, \frac12)$ và $[\frac12, 1]$, nên $\int \varphi_1 \, dm = \frac58$. Với $n \ge 2$ phép cắt tại $n$ không có vai trò gì, và $\varphi_n = 2^{-n} k$ trên $[k/2^{n+1}, (k + 1)/2^{n+1})$ với $k = 0, \dots, 2^{n+1} - 1$. Vậy $\int \varphi_n \, dm = 2^{-n} \cdot 2^{-n-1} \sum k = 1 - 2^{-n-1}$, và giới hạn là $1 = \int_0^1 2x \, dx$.
2. $0 \le \int g \le \int f = 0$, nên $\int g \, d\mu = 0$.
3. Các $\varphi_n$ tăng tới $\mathbf{1}_{[0, \infty)}$, nên $\int \mathbf{1}_{[0, \infty)} \, dm = \lim n = \infty$.
:::

::: answer chk:lint-examples
1. Theo @prop:lint-counting, $\sum \big( \frac1n - \frac{1}{n+1} \big) = 1$.
2. $(1 + 1) + (4 + 1) = 7$.
3. $\{f > 0\}$ là hợp của các tập $\{f > 1/n\}$, nên một trong số chúng không đếm được, do đó vô hạn. Khi đó $\int f \, d\mu \ge \frac1n \mu\{f > 1/n\} = \infty$.
:::

::: answer chk:lint-integrable
1. $f = x(x - 1)(x + 1)$ dương trên $(-1, 0) \cup (1, 2]$. Vậy $f^+ = x^3 - x$ ở đó và bằng $0$ ở những chỗ khác, còn $f^- = x - x^3$ trên $[-2, -1) \cup (0, 1)$ và bằng $0$ ở những chỗ khác.
2. Không: $\int_1^b \frac{dx}{x} = \log b \to \infty$. Có: $\int_1^\infty \frac{dx}{x^2} = 1$. Cả hai suy ra từ @thm:lint-improper.
3. $m\{|f| \ge 10\} \le \frac{5}{10} = \frac12$.
:::

::: answer chk:lint-riemann
1. Nó không khả tích Riemann (@prop:ri-dirichlet). Nó là một hàm đơn giản với tích phân Lebesgue $m(\mathbb{Q} \cap [0, 1]) = 0$.
2. Có. $|\cos x / x^2| \le 1/x^2$, nên tích phân suy rộng của giá trị tuyệt đối hội tụ, và @thm:lint-improper áp dụng được.
3. Mỗi số hạng $k \, 2^{-n}$ với $k = \lfloor 2^n f(x_i) \rfloor$ không vượt quá $f(x_i)$ và lớn hơn $f(x_i) - 2^{-n}$. Vậy tổng Lebesgue nằm dưới tổng Riemann, cách nó ít hơn $2^{-n}$.
:::

::: answer chk:lint-functional
1. $2$, theo phần 2 của @prop:lint-translation với $y = -5$.
2. Theo phần 1, $\int y \, d(T_*m) = \int_0^1 x^2 \, dx = \frac13$.
3. $\delta = 0.0025$. Nếu $m(A) = a$ thì $\int_A x^{-1/2} \, dx \le \int_0^a x^{-1/2} \, dx = 2\sqrt{a}$, vì $A \setminus (0, a)$ và $(0, a) \setminus A$ có cùng độ đo, và $f \le a^{-1/2}$ trên tập thứ nhất còn $f \ge a^{-1/2}$ trên tập thứ hai. Với $a < 0.0025$ số này nhỏ hơn $0.1$.
:::

::: answer chk:lint-link-p1
1. $X = 1 \cdot \mathbf{1}_{\{X = 1\}} + 2 \cdot \mathbf{1}_{\{X = 2\}} + 3 \cdot \mathbf{1}_{\{X = 3\}}$, nên $\mathbb{E}[X] = \frac12 + \frac23 + \frac12 = \frac53$.
2. $\mathbb{E}[X^2] = \int_0^1 x^2 \, dx = \frac13$.
3. $X^2 = 0$ hầu chắc chắn theo @prop:lint-zero-ae, nên $X = 0$ hầu chắc chắn.
:::

## Bài tập

::: solution exr:lint-three-values
Với độ đo Lebesgue, $2 + 3 + \frac12 \cdot 4 = 7$. Với các điểm nguyên, $[0, 2)$ chứa $2$ điểm, $[2, 3)$ chứa $1$ điểm và $[3, 7)$ chứa $4$ điểm, nên tích phân lại là $2 + 3 + 2 = 7$. Với $\delta_{5/2}$ tích phân là $\varphi(5/2) = 3$.
:::

::: solution exr:lint-counting-finite
$f$ nhận nhiều nhất $n$ giá trị, và mọi tập đều đo được, nên $f$ là hàm đơn giản. Dạng chuẩn của nó là $\sum_v v \, \mathbf{1}_{\{f = v\}}$, và $\mu\{f = v\}$ là số các $k$ có $f(k) = v$. Vậy $\int f \, d\mu = \sum_v v \, \#\{k : f(k) = v\} = \sum_k f(k)$. Với $f$ thực, $\int |f| \, d\mu = \sum_k |f(k)| < \infty$. Cuối cùng $\int k^2 \, d\mu(k) = \frac{n(n + 1)(2n + 1)}{6}$.
:::

::: solution exr:lint-parts-sine
Trên $[0, 2\pi]$, $f^+ = \sin x$ trên $[0, \pi]$ và bằng $0$ sau đó, còn $f^- = -\sin x$ trên $[\pi, 2\pi]$ và bằng $0$ trước đó. Theo @thm:lint-riemann, $\int f^+ = 2$, $\int f^- = 2$, $\int f = 0$ và $\int |f| = 4$. Trên $[0, \frac{3\pi}{2}]$, $\int f^+ = 2$ và $\int f^- = \int_\pi^{3\pi/2} (-\sin x) \, dx = 1$, nên $\int f = 1$ và $\int |f| = 3$.
:::

::: solution exr:lint-form-independent
Các tập $A_i \cap B_j$ rời nhau, và $A_i$ là hợp của $A_i \cap B_1, \dots, A_i \cap B_l$. Vậy $\mu(A_i) = \sum_j \mu(A_i \cap B_j)$, và tương tự với $B_j$. Nếu $A_i \cap B_j$ khác rỗng thì một điểm trong nó cho $a_i = b_j$. Nếu nó rỗng thì độ đo của nó bằng $0$. Trong cả hai trường hợp $a_i \mu(A_i \cap B_j) = b_j \mu(A_i \cap B_j)$, nên
$$ \sum_i a_i \mu(A_i) = \sum_{i, j} a_i \mu(A_i \cap B_j) = \sum_{i, j} b_j \mu(A_i \cap B_j) = \sum_j b_j \mu(B_j) . $$
:::

::: solution exr:lint-markov-square
1. $\int_0^2 x^2 \, dx = \frac83$, và $m\{x^2 \ge t\} = m([\sqrt t, 2]) = 2 - \sqrt t$ với $0 \le t \le 4$. Tại $t = 1$ giá trị chính xác là $1$ và chặn là $\frac83$. Tại $t = 3$ giá trị chính xác là $2 - \sqrt3 \approx 0.268$ và chặn là $\frac89 \approx 0.889$.
2. Đặt $h = g - t \mathbf{1}_{\{g \ge t\}} \ge 0$. Theo @thm:lint-additive, $\int g = \int h + t \mu\{g \ge t\}$, và mọi số hạng đều hữu hạn. Vậy đẳng thức xảy ra đúng khi $\int h = 0$, tức là $h = 0$ hầu khắp nơi theo @prop:lint-zero-ae. Mà $h = 0$ tại một điểm đúng khi $g = 0$ hoặc $g = t$ tại điểm đó.
:::

::: solution exr:lint-inverse-sqrt
Mỗi $s_n$ nhận hữu hạn giá trị, mỗi giá trị trên một hợp hữu hạn các khoảng và điểm, nên $s_n$ là hàm đơn giản. Các $s_n$ tăng tới $f$ tại mỗi điểm, với $f(0) = 0$. Trên $((k - 1)/2^n, k/2^n)$ giá trị là $(k/2^n)^{-1/2}$, nên với $N = 2^n$
$$ \int s_n \, dm = \sum_{k=1}^N 2^{-n} (k/2^n)^{-1/2} = 2^{-n/2} \sum_{k=1}^N k^{-1/2} . $$
Các chặn suy ra từ $\int_k^{k+1} x^{-1/2} \, dx \le k^{-1/2} \le \int_{k-1}^k x^{-1/2} \, dx$, bất đẳng thức thứ hai với $k \ge 2$. Chúng cho $2\sqrt{1 + 2^{-n}} - 2^{1 - n/2} \le \int s_n \le 2 - 2^{-n/2}$. Cả hai vế dần tới $2$, nên $\int f \, dm = 2$ theo @thm:lint-simple-increasing.
:::

::: solution exr:lint-dirichlet
$f_n$ bằng $0$ trừ tại $n$ điểm, nên tích phân Riemann của nó bằng $0$. Ngoài ra $f_n \le f_{n+1}$. Tại $x = q_k$, $f_n(x) = 1$ với $n \ge k$, và tại $x$ vô tỉ, $f_n(x) = 0$. Vậy $f_n \to \mathbf{1}_{\mathbb{Q} \cap [0, 1]}$, hàm này không khả tích Riemann theo @prop:ri-dirichlet. Các $f_n$ là hàm đơn giản với tích phân $0$, nên @thm:lint-simple-increasing cho tích phân Lebesgue của giới hạn bằng $0$, đúng như phải thế vì $m(\mathbb{Q}) = 0$. Theo @thm:lint-linear, $\int_0^1 \mathbf{1}_{[0, 1] \setminus \mathbb{Q}} \, dx = 1 - 0 = 1$.
:::

::: solution exr:lint-dirac-sum
Chứng minh của @prop:lint-counting cũng chạy được trên các tập Borel: với $\varphi$ đơn giản, $\int \varphi \, d\mu = \sum_k 2^{-k} \varphi(1/k)$, và các hàm bậc thang cho kết quả này với mỗi $f \ge 0$ đo được. Vậy $\mu([0, 1]) = \sum 2^{-k} = 1$, $\int x \, d\mu = \sum_k \frac{2^{-k}}{k} = \log 2$, và $\int x^{-1} \, d\mu = \sum_k k \, 2^{-k} = 2$. Vậy $x^{-1}$ khả tích, dù nó bằng $\infty$ tại $0$: điểm $0$ có độ đo $0$. Mỗi $1/k$ là số hữu tỉ, nên $\mu$ của tập các số vô tỉ bằng $0$.
:::

::: solution exr:lint-dilation
Đặt $g(x) = e^{-x^2/2}$. Khi đó $e^{-(x - a)^2/(2\sigma^2)} = g((x - a)/\sigma)$. Theo phần 2 của @prop:lint-translation phép tịnh tiến một đoạn $a$ không làm đổi tích phân, và theo phần 3 với $r = 1/\sigma$, $\int g(x/\sigma) \, dx = \sigma \int g = \sigma \sqrt{2\pi}$. Tích phân thứ nhất là một tích phân Lebesgue theo @thm:lint-improper trên $[0, \infty)$ và trên $(-\infty, 0]$, vì $g \ge 0$ liên tục và tích phân suy rộng của nó hội tụ.
:::

::: solution exr:lint-finite-not-integrable
Đặt $f(x) = 1/x$ với $x > 0$ và $f(0) = 0$. Theo @thm:lint-improper, $\int f \, dm = \lim_{c \to 0^+} \int_c^1 \frac{dx}{x} = \lim (-\log c) = \infty$. Với độ đo đếm, $a_n = 1/n$ có $\int a \, d\mu = \sum 1/n = \infty$.
:::

::: solution exr:lint-simple-increasing-egorov
Ta phải chứng minh $\lim \int \varphi_n \ge \int \psi$ với mỗi hàm đơn giản $\psi \le f$, vì chiều kia đúng nhờ tính đơn điệu. Các $\varphi_n$ và $f$ có giá trị thực và $\mu(X) < \infty$, nên định lý Egorov cho một tập $E$ với $\mu(X \setminus E) < \varepsilon$ trên đó $\varphi_n \to f$ đều. Với $n$ đủ lớn, $\varphi_n \ge f - \varepsilon \ge \psi - \varepsilon$ trên $E$. Vậy $\varphi_n + \varepsilon \mathbf{1}_E \ge \psi \mathbf{1}_E$ ở mọi nơi, và $\psi \le \psi \mathbf{1}_E + M \mathbf{1}_{X \setminus E}$. Theo @prop:lint-well-defined,
$$ \int \varphi_n \, d\mu \ge \int \psi \mathbf{1}_E \, d\mu - \varepsilon \mu(E) \ge \int \psi \, d\mu - M\varepsilon - \varepsilon \mu(X) . $$
Cho $n \to \infty$ rồi $\varepsilon \to 0$, và lấy cận trên đúng theo $\psi$.
:::

::: solution exr:lint-linear-ae
Đặt $N = \{|f| = \infty\} \cup \{|g| = \infty\}$. Theo @prop:lint-finite-ae, $\mu(N) = 0$. Các hàm $f \mathbf{1}_{N^c}$ và $g \mathbf{1}_{N^c}$ có giá trị thực, khả tích, và bằng $f$ và $g$ hầu khắp nơi, nên chúng có cùng tích phân theo @prop:lint-zero-ae. Mà $h = f \mathbf{1}_{N^c} + g \mathbf{1}_{N^c}$, và @thm:lint-linear cho $\int h = \int f + \int g$.
:::

::: solution exr:lint-riemann-upper
Một mảnh của $P_{n+1}$ nằm trong một mảnh của $P_n$, và cận trên đúng trên một tập nhỏ hơn thì nhỏ hơn. Vậy $S_1 \ge S_2 \ge \dots \ge f$, và các $S_1 - S_n \ge 0$ là hàm đơn giản và tăng. Tại mỗi điểm liên tục của $f$ không thuộc $P_n$ nào, $S_n \to f$. Vậy $S_1 - S_n \to S_1 - f$ ngoài một tập không $N$, như trong chứng minh của @thm:lint-riemann. Khi đó @thm:lint-simple-increasing, áp dụng với thừa số $\mathbf{1}_{N^c}$, cho
$$ \int (S_1 - f) \, dm = \lim_n \int (S_1 - S_n) \, dm = U(f, P_1) - \lim_n U(f, P_n) . $$
Mọi số này đều hữu hạn, và @thm:lint-linear cho $\int f \, dm = \lim_n U(f, P_n)$, chính là tích phân Riemann theo @cor:ri-sequence-of-partitions.
:::

::: solution exr:lint-absolute-continuity-sequences
1. Cho $\varepsilon > 0$ và lấy $\delta$ từ @thm:lint-absolute-continuity. Theo @prop:lint-markov, $\mu\{|f| > M\} \le \frac1M \int |f| \, d\mu < \delta$ khi $M > \int |f| / \delta$. Khi đó $\int_{\{|f| > M\}} |f| \, d\mu < \varepsilon$.
2. Với $x < y$, $F(y) - F(x) = \int_{(x, y]} f \, dt$, theo @thm:lint-linear trong mỗi trường hợp về dấu của $x$ và $y$. Vậy $|F(y) - F(x)| \le \int_{(x, y]} |f| \, dt < \varepsilon$ khi $y - x < \delta$.
3. $\int_{(0, \delta)} \frac{dx}{x} = \infty$ với mỗi $\delta > 0$, và $\{1/x > M\} = (0, 1/M)$ với $M \ge 1$. Vậy cả hai khẳng định đều sai.
:::

::: solution exr:lint-lebesgue-1904
Đặt $\varphi = \sum_i y_{i-1} \mathbf{1}_{E_i}$ và $\psi = \sum_i y_i \mathbf{1}_{E_i}$. Các $E_i$ đo được, rời nhau, và phủ $[a, b]$. Vậy $\varphi \le f < \psi$ và $\psi - \varphi \le \max_i (y_i - y_{i-1})$. Cả hai bị chặn trên một tập có độ đo hữu hạn, nên chúng khả tích, và theo @thm:lint-linear $\int \varphi = s$ và $\int \psi = S$. Tính đơn điệu cho $s \le \int f \le S$, và $S - s = \sum_i (y_i - y_{i-1}) m(E_i) \le (b - a) \max_i (y_i - y_{i-1})$. Lebesgue lấy giới hạn chung của $s$ và $S$ làm tích phân của mình. Ở đây $s$ và $S$ là tích phân của các hàm đơn giản nằm dưới và nằm trên $f$. Với $f$ bị chặn trên một tập có độ đo hữu hạn, hai giới hạn này trùng với cận trên đúng của @def:lint-nonnegative. Cận trên đúng vẫn dùng được khi $f$ không bị chặn hoặc $\mu(X) = \infty$, khi đó các tổng trên có thể bằng vô hạn.
:::

::: solution exr:lint-daniell-1918
1. Các hàm bậc thang là hàm đơn giản và khả tích trên $[a, b]$. Các $s_1 - s_n \ge 0$ tăng và dần tới $s_1$ tại mỗi điểm. Theo @thm:lint-simple-increasing, $\int (s_1 - s_n) \to \int s_1$, nên $\int s_n = \int s_1 - \int (s_1 - s_n) \to 0$.
2. Theo định lý Dini, sự hội tụ là đều trên tập compact $[a, b]$, nên $\int_a^b h_n \le (b - a) \max h_n \to 0$.
3. Đặt $h_n(x) = \max(0, 1 - nx)$. Khi đó các $h_n \ge 0$ liên tục và bị chặn, $h_n \downarrow 0$ tại mỗi $x \in (0, 1]$, và $I(h_n) = 1$ với mỗi $n$. Vậy $I$ tuyến tính và dương, nhưng không thỏa điều kiện Daniell. Chương 6 chỉ ra rằng tích phân theo một độ đo thỏa điều kiện này, nên $I$ không là tích phân theo độ đo nào trên $(0, 1]$.
:::

::: solution exr:lint-level-compute
Tổng Riemann cách giá trị chính xác $0.378530$ không quá $6 \times 10^{-9}$. Các tổng Lebesgue cho

| $n$ | giá trị chính xác trừ tổng Lebesgue | khoảng cách giữa hai tổng chia cho $2^{-n}$ |
|---|---|---|
| $2$ | $0.1126$ | $0.450$ |
| $4$ | $0.0311$ | $0.497$ |
| $6$ | $7.70 \times 10^{-3}$ | $0.493$ |
| $8$ | $1.96 \times 10^{-3}$ | $0.501$ |
| $10$ | $4.89 \times 10^{-4}$ | $0.501$ |
| $12$ | $1.22 \times 10^{-4}$ | $0.500$ |
| $14$ | $3.05 \times 10^{-5}$ | $0.500$ |
| $16$ | $7.63 \times 10^{-6}$ | $0.500$ |

Khoảng cách giữa hai tổng tại một ô bằng $2^{-n}$ nhân với phần lẻ của $2^n f(x_i)$. Với $n$ lớn các phần lẻ này phân bố đều trên $[0, 1)$, nên trung bình của chúng dần tới $\frac12$, và sai số của tổng Lebesgue vào khoảng $2^{-n-1}$.
:::

::: solution exr:lint-lean
`lintegral_indicator_one` phát biểu khẳng định thứ nhất cho một tập đo được. Với khoảng, `Real.volume_Icc` cho độ đo `ENNReal.ofReal (2 - 0)`, và `norm_num` kết thúc chứng minh.

```lean
import Mathlib

open MeasureTheory

theorem lintegral_indicator_one_example {α : Type*} [MeasurableSpace α] (μ : Measure α)
    {s : Set α} (hs : MeasurableSet s) :
    ∫⁻ x, s.indicator 1 x ∂μ = μ s :=
  lintegral_indicator_one hs

example : ∫⁻ x, (Set.Icc (0 : ℝ) 2).indicator 1 x = 2 := by
  rw [lintegral_indicator_one measurableSet_Icc, Real.volume_Icc]
  norm_num
```
:::
