---
title: Bài tập
source: content/N6-measure/05-lebesgue-integral/exercises.md
source_hash: "5ced607c"
translator: agent
reviewed_by: ""
---

::: exercise exr:lint-three-values {level=1}
Cho $\varphi = \mathbf{1}_{[0, 2)} + 3 \cdot \mathbf{1}_{[2, 3)} + \frac12 \mathbf{1}_{[3, 7)}$ trên $\mathbb{R}$. Tính $\int \varphi \, d\mu$ với độ đo Lebesgue, với độ đo $\mu(E) = \#(E \cap \mathbb{Z})$ trên các tập Borel, và với $\delta_{5/2}$.
:::

::: exercise exr:lint-counting-finite {level=1}
Cho $X = \{1, \dots, n\}$ với độ đo đếm. Từ @def:lint-simple-integral, chứng minh rằng mọi $f : X \to [0, \infty)$ là hàm đơn giản với $\int f \, d\mu = \sum_{k=1}^n f(k)$, và mọi $f : X \to \mathbb{R}$ đều khả tích. Tính $\int k^2 \, d\mu(k)$.
:::

::: exercise exr:lint-parts-sine {level=1}
Tìm $f^+$ và $f^-$ cho $f(x) = \sin x$ trên $[0, 2\pi]$, và tính $\int f^+$, $\int f^-$, $\int f$ và $\int |f|$. Làm tương tự trên $[0, \frac{3\pi}{2}]$.
:::

::: exercise exr:lint-form-independent {level=2}
Cho $\sum_{i=1}^k a_i \mathbf{1}_{A_i} = \sum_{j=1}^l b_j \mathbf{1}_{B_j}$, trong đó các $A_i$ rời nhau với hợp là $X$, các $B_j$ rời nhau với hợp là $X$, và mọi $a_i, b_j \ge 0$. Chứng minh rằng $\sum_i a_i \mu(A_i) = \sum_j b_j \mu(B_j)$ mà không dùng @prop:lint-well-defined.
:::

::: exercise exr:lint-markov-square {level=2}
Cho $f(x) = x^2$ trên $[0, 2]$ với độ đo Lebesgue.

1. So sánh chặn của @prop:lint-markov với giá trị chính xác của $m\{f \ge t\}$ khi $t = 1$ và $t = 3$.
2. Cho $g \ge 0$ đo được với $\int g \, d\mu < \infty$, và cho $t > 0$. Chứng minh rằng bất đẳng thức Markov cho $g$ trở thành đẳng thức đúng khi $g \in \{0, t\}$ hầu khắp nơi.
:::

::: exercise exr:lint-inverse-sqrt {level=2}
Cho $s_n$ là các hàm bậc thang của @ex:leb-unbounded trong N3, tăng tới $f(x) = x^{-1/2}$ trên $(0, 1]$. Chứng minh rằng các $s_n$ là hàm đơn giản, và dùng @thm:lint-simple-increasing cùng các chặn $2\sqrt{N + 1} - 2 \le \sum_{k=1}^N k^{-1/2} \le 2\sqrt{N} - 1$ để chứng minh $\int_{(0, 1]} f \, dm = 2$.
:::

::: exercise exr:lint-dirichlet {level=2}
Cho $q_1, q_2, \dots$ là một cách liệt kê các số hữu tỉ trong $[0, 1]$, và cho $f_n = \mathbf{1}_{\{q_1, \dots, q_n\}}$. Chứng minh rằng mỗi $f_n$ khả tích Riemann với tích phân $0$, rằng các $f_n$ tăng tới $\mathbf{1}_{\mathbb{Q} \cap [0, 1]}$, một hàm không khả tích Riemann, và rằng các tích phân Lebesgue hành xử tốt. $\int_0^1 \mathbf{1}_{[0, 1] \setminus \mathbb{Q}} \, dx$ bằng bao nhiêu?
:::

::: exercise exr:lint-dirac-sum {level=2}
Cho $\mu = \sum_{k=1}^\infty 2^{-k} \delta_{1/k}$ trên các tập Borel của $[0, 1]$. Tính $\mu([0, 1])$, $\int x \, d\mu$ và $\int x^{-1} \, d\mu$, với $x^{-1} = \infty$ tại $0$. Hàm $x^{-1}$ có khả tích theo $\mu$ không? $\mu$ có bằng $0$ trên tập các số vô tỉ không?
:::

::: exercise exr:lint-dilation {level=2}
Dùng $\int_{\mathbb{R}} e^{-x^2/2} \, dx = \sqrt{2\pi}$ và @prop:lint-translation để tính $\int_{\mathbb{R}} e^{-(x - a)^2/(2\sigma^2)} \, dx$ với $a \in \mathbb{R}$ và $\sigma > 0$. Vì sao tích phân thứ nhất là một tích phân Lebesgue?
:::

::: exercise exr:lint-finite-not-integrable {level=2}
Chứng minh rằng chiều đảo của @prop:lint-finite-ae không đúng: tìm một hàm đo được $f : [0, 1] \to [0, \infty)$ với $\int f \, dm = \infty$. Tìm một dãy $a$ với $a_n \to 0$ mà không khả tích theo độ đo đếm trên $\mathbb{N}$.
:::

::: exercise exr:lint-simple-increasing-egorov {level=3}
Hãy cho một chứng minh thứ hai của @thm:lint-simple-increasing khi $\mu(X) < \infty$ và $f$ nhận giá trị hữu hạn. Cho $\psi \le f$ là hàm đơn giản và $\varepsilon > 0$, và dùng định lý Egorov (@thm:mfn-egorov) để chứng minh $\lim_n \int \varphi_n \, d\mu \ge \int \psi \, d\mu - \varepsilon (M + \mu(X))$, trong đó $M = \max \psi$.
:::

::: exercise exr:lint-linear-ae {level=3}
Cho $f$ và $g$ khả tích, nhận giá trị trong $\overline{\mathbb{R}}$. Khi đó $f + g$ có thể không xác định tại một số điểm. Đặt $h = f + g$ tại những điểm mà cả $f$ và $g$ đều hữu hạn, và $h = 0$ ở những chỗ khác. Chứng minh rằng $h$ khả tích và $\int h \, d\mu = \int f \, d\mu + \int g \, d\mu$.
:::

::: exercise exr:lint-riemann-upper {level=3}
Hãy cho một chứng minh thứ hai của công thức trong @thm:lint-riemann bằng các hàm bậc thang trên. Gọi $S_n$ là hàm bằng cận trên đúng của $f$ trên mỗi mảnh mở của $P_n$, và bằng $f$ tại các điểm của $P_n$. Chứng minh rằng các hàm đơn giản $S_1 - S_n$ tăng tới $S_1 - f$ hầu khắp nơi, và suy ra $\int f \, dm = \lim_n U(f, P_n)$.
:::

::: exercise exr:lint-absolute-continuity-sequences {level=3}
Cho $f$ khả tích.

1. Chứng minh rằng $\int_{\{|f| > M\}} |f| \, d\mu \to 0$ khi $M \to \infty$. Dùng @prop:lint-markov và @thm:lint-absolute-continuity.
2. Chứng minh rằng $F(x) = \int_0^x f(t) \, dt$ liên tục đều trên $\mathbb{R}$ khi $f$ khả tích trên $\mathbb{R}$.
3. Với $f(x) = 1/x$ trên $(0, 1]$, chứng minh rằng phần 1 và @thm:lint-absolute-continuity không đúng.
:::

::: exercise exr:lint-lebesgue-1904 {level=4 source=lebesgue1904}
Các bài giảng năm 1904 của Lebesgue chia miền giá trị của một hàm bị chặn thành các mảnh [@lebesgue1904]. Cho $f$ đo được trên $[a, b]$ với $l \le f < L$. Với $l = y_0 < y_1 < \dots < y_n = L$, đặt $E_i = \{y_{i-1} \le f < y_i\}$, và đặt
$$ s = \sum_{i=1}^n y_{i-1} \, m(E_i), \qquad S = \sum_{i=1}^n y_i \, m(E_i) . $$
Chứng minh rằng $s \le \int_a^b f \, dx \le S$ và $S - s \le (b - a) \max_i (y_i - y_{i-1})$. Vậy cả hai tổng tiến tới tích phân khi các mảnh nhỏ dần, và đó là định nghĩa của Lebesgue. Hãy so sánh nó với @def:lint-nonnegative.
:::

::: exercise exr:lint-daniell-1918 {level=4 source=daniell1918}
Daniell xây dựng một tích phân từ một ánh xạ tuyến tính $I$ trên một không gian hàm với một điều kiện: nếu $h_n \ge 0$ và $h_n \downarrow 0$ tại mỗi điểm thì $I(h_n) \to 0$ [@daniell1918].

1. Cho $s_n \ge 0$ là các hàm bậc thang trên $[a, b]$ với $s_n \downarrow 0$ tại mỗi điểm. Dùng @thm:lint-simple-increasing để chứng minh $\int_a^b s_n \to 0$.
2. Chứng minh điều tương tự cho các hàm liên tục $h_n \ge 0$ trên $[a, b]$ với $h_n \downarrow 0$, nhờ định lý Dini.
3. Giải thích vì sao điều kiện không thỏa với ánh xạ $I(h) = \lim_{x \to 0^+} h(x)$ trên các hàm liên tục bị chặn trên $(0, 1]$ mà giới hạn đó tồn tại.
:::

::: exercise exr:lint-level-compute {level=2 compute=true}
Chạy @alg:lint-level-sum cho $f(x) = x \sin(1/x)$ trên $[0, 1]$ với $M = 2^{20}$ ô và $n = 2, 4, \dots, 16$. Lập bảng sai số của tổng Lebesgue và tỉ số giữa khoảng cách của hai tổng và $2^{-n}$. Giải thích giới hạn của tỉ số này.
:::

::: exercise exr:lint-lean {level=2 lean=true}
Trong Lean với Mathlib, tích phân của một hàm $X \to [0, \infty]$ được viết là `∫⁻ x, f x ∂μ`. Chứng minh rằng tích phân của hàm chỉ thị của một tập đo được `s` bằng `μ s`, bằng `lintegral_indicator_one`. Sau đó chứng minh `∫⁻ x, (Set.Icc (0 : ℝ) 2).indicator 1 x = 2` với độ đo Lebesgue `volume`.
:::
