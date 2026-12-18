---
title: Bài tập
source: content/N6-measure/03-lebesgue-measure/exercises.md
source_hash: "5048f452"
translator: agent
reviewed_by: ""
---

::: exercise exr:omeas-rationals-cover {level=1}
Cho $q_1, q_2, \dots$ là một cách liệt kê các số hữu tỉ trong $[0, 1]$.

1. Phủ mười số đầu tiên bằng các khoảng có tổng độ dài không quá $0.01$, và nói cách tiếp tục sao cho tổng độ dài của mọi khoảng vẫn không quá $0.01$.
2. Chứng minh rằng tập các số vô tỉ trong $[0, 1]$ có độ đo ngoài $1$.
:::

::: exercise exr:omeas-floor {level=1}
Cho $F(x) = \lfloor x \rfloor$. Tìm $\mu_F((0, \frac52])$, $\mu_F([0, 1))$ và $\mu_F(\{3\})$. Chứng minh rằng $\mu_F(B)$ là số các số nguyên thuộc $B$ với mọi tập Borel $B$.
:::

::: exercise exr:omeas-simple-outer {level=2}
Cho $X = \{1, 2, 3\}$. Với mỗi hàm tập dưới đây, kiểm tra rằng nó là một độ đo ngoài và tìm mọi tập đo được Carathéodory của nó.

1. $\mu^*(\emptyset) = 0$ và $\mu^*(E) = 1$ với $E \ne \emptyset$.
2. $\mu^*(\emptyset) = 0$, $\mu^*(E) = 1$ nếu $E$ có một hoặc hai điểm, và $\mu^*(X) = 2$.
3. $\mu^*(E) = 1$ nếu $1 \in E$ và $\mu^*(E) = 0$ trong trường hợp còn lại.
:::

::: exercise exr:omeas-stieltjes-points {level=2}
Cho $F$ tăng và liên tục phải, và viết $F(a-)$ cho giới hạn của $F(x)$ khi $x$ tăng tới $a$.

1. Chứng minh rằng $\mu_F(\{a\}) = F(a) - F(a-)$, $\mu_F((a, b)) = F(b-) - F(a)$ và $\mu_F([a, b]) = F(b) - F(a-)$.
2. Chứng minh rằng $\mu_F$ không có nguyên tử khi và chỉ khi $F$ liên tục.
3. Chứng minh rằng $\mu_F$ có nhiều nhất đếm được nguyên tử.
:::

::: exercise exr:omeas-left-continuous {level=2}
Cho $F(x) = 0$ với $x \le 0$ và $F(x) = 1$ với $x > 0$. Hàm $F$ này tăng nhưng không liên tục phải. Định nghĩa $\mu_0((a, b]) = F(b) - F(a)$ trên các khoảng, như trong @def:omeas-stieltjes.

1. Viết $(0, 1]$ thành một hợp rời của các khoảng $(a_j, b_j]$ với $\sum_j \mu_0((a_j, b_j]) \ne \mu_0((0, 1])$. Vậy $\mu_0$ không phải là một tiền độ đo.
2. Cho $\tilde F$ là hàm liên tục phải bằng $F$ ở ngoài $0$. $\mu_{\tilde F}$ là độ đo nào?
:::

::: exercise exr:omeas-finite-union {level=2}
Cho $E \subseteq \mathbb{R}$ đo được Lebesgue với $m(E) < \infty$, và cho $\varepsilon > 0$. Chứng minh rằng có một hợp hữu hạn $J$ của các khoảng mở với $m(E \triangle J) < \varepsilon$. Dùng @thm:omeas-regularity và sự kiện rằng một tập con mở của $\mathbb{R}$ là một hợp rời đếm được của các khoảng mở.
:::

::: exercise exr:omeas-quantile-examples {level=2}
Tìm hàm phân vị $G$ của @prop:omeas-quantile và kiểm tra @eq:omeas-quantile cho một tập $B$ trong mỗi trường hợp.

1. $F$ là hàm phân phối của một con xúc xắc cân đối, với các bước nhảy $\frac16$ tại $1, 2, \dots, 6$.
2. $F$ là hàm Cantor trên $[0, 1]$, với $F = 0$ khi $x < 0$ và $F = 1$ khi $x > 1$. Tìm $G(\frac12)$ và $G(\frac14)$, và chứng minh rằng $G(u)$ thuộc tập Cantor với mọi $u \in (0, 1)$.
:::

::: exercise exr:omeas-dyadic-counts {level=2 compute=true}
Cho $A_k(K)$ là diện tích dyadic ngoài của một tập $K \subseteq \mathbb{R}^2$, như trong @alg:omeas-dyadic.

1. Chứng minh rằng $A_k(K) \to m(K)$ với mọi tập compact $K$. So sánh với @prop:omeas-jordan, mệnh đề này cần cả các số đếm trong.
2. Chạy `DyadicCounts` từ `examples/N6/outer` cho hình tròn đơn vị. Với $k$ nào thì khoảng cách giữa diện tích ngoài và diện tích trong lần đầu tiên xuống dưới $0.01$?
3. Chạy nó cho dải Cantor béo $S \times [0, 1]$ của @sec:omeas-rn với $k \le 10$. Sai số $A_k - \frac12$ thay đổi thế nào khi $k$ tăng thêm $2$? So sánh với hình tròn.
:::

::: exercise exr:omeas-lean {level=2 lean=true}
Trong Lean với Mathlib, `volume` là độ đo Lebesgue trên `ℝ`. Chứng minh:

1. `volume (Set.Icc (1 : ℝ) 3) = 2`;
2. `volume ({a} : Set ℝ) = 0` với mọi `a : ℝ`;
3. `volume (Set.Ioc (0 : ℝ) 1 ∪ Set.Ioc 2 4) = 3`.

Dùng `Real.volume_Icc`, `Real.volume_Ioc`, `MeasureTheory.measure_singleton` và `MeasureTheory.measure_union`.
:::

::: exercise exr:omeas-lebesgue-original {level=3}
Cho $A \subseteq [a, b]$. Chứng minh rằng $A$ đo được Lebesgue khi và chỉ khi @eq:omeas-lebesgue-original đúng. Với chiều khó, lấy các tập Borel $G \supseteq A$ và $H \supseteq [a, b] \setminus A$ nằm trong $[a, b]$ với $m(G) = m^*(A)$ và $m(H) = m^*([a, b] \setminus A)$, rồi xét $G \cap H$.
:::

::: exercise exr:omeas-completion {level=3}
Cho $\mu_0$ là một tiền độ đo $\sigma$-hữu hạn trên một đại số $\mathcal{A}$ các tập con của $X$, cho $\mu^*$ là độ đo ngoài @eq:omeas-induced-outer của nó, và cho $\mu$ là độ đo trên $\mathcal{M}_{\mu^*}$ của @thm:omeas-extension.

1. Cho $E \in \mathcal{M}_{\mu^*}$ với $\mu(E) < \infty$. Chứng minh rằng có $B \in \sigma(\mathcal{A})$ với $E \subseteq B$ và $\mu(B \setminus E) = 0$.
2. Chứng minh rằng mọi $E \in \mathcal{M}_{\mu^*}$ có dạng $B \setminus N$, trong đó $B \in \sigma(\mathcal{A})$ và $N$ là một tập con của một tập $Z \in \sigma(\mathcal{A})$ với $\mu(Z) = 0$.
3. Điều này nói gì về $\mathcal{L}$ và các tập Borel?
:::

::: exercise exr:omeas-non-borel {level=3}
Cho $c$ là hàm Cantor và $\varphi(x) = x + c(x)$ với $x \in [0, 1]$.

1. Chứng minh rằng $\varphi$ là một ánh xạ liên tục, tăng ngặt từ $[0, 1]$ lên $[0, 2]$, và $m(\varphi(C)) = 1$ với tập Cantor $C$.
2. Chứng minh rằng mọi tập $P$ với $m^*(P) > 0$ đều chứa một tập không đo được Lebesgue. Dùng một tập Vitali $V$ và các tập $P \cap (V + q)$.
3. Cho $W \subseteq \varphi(C)$ không đo được và $A = \varphi^{-1}(W)$. Chứng minh rằng $A$ đo được Lebesgue nhưng không phải là một tập Borel.
:::

::: exercise exr:omeas-steinhaus {level=3}
Cho $E \subseteq \mathbb{R}$ đo được Lebesgue với $m(E) > 0$. Chứng minh rằng tập $E - E = \{ x - y : x, y \in E \}$ chứa một khoảng $(-\delta, \delta)$. Bắt đầu từ một tập compact $K \subseteq E$ và một tập mở $U \supseteq K$ với $0 < m(K)$ và $m(U) < 2 m(K)$.
:::

::: exercise exr:omeas-metric-outer {level=4}
Một độ đo ngoài $\mu^*$ trên $\mathbb{R}^n$ là một *độ đo ngoài metric* nếu $\mu^*(A \cup B) = \mu^*(A) + \mu^*(B)$ mỗi khi khoảng cách giữa $A$ và $B$ dương. Chứng minh rằng mọi tập đóng, và do đó mọi tập Borel, đều đo được Carathéodory đối với một độ đo ngoài metric. Với một tập đóng $F$ và một tập thử $E$, dùng các tập $R_j = \{ x \in E \setminus F : \frac{1}{j+1} \le d(x, F) < \frac1j \}$.
:::

::: exercise exr:omeas-caratheodory-linear {level=4}
Với $E \subseteq \mathbb{R}^2$ và $\delta > 0$, cho $\Lambda_\delta(E)$ là cận dưới đúng của $\sum_j \operatorname{diam} U_j$ trên mọi phủ đếm được của $E$ bằng các tập $U_j$ có đường kính nhỏ hơn $\delta$, và cho $\Lambda(E) = \lim_{\delta \to 0} \Lambda_\delta(E)$. Đây là độ đo tuyến tính của Carathéodory [@caratheodory1914].

1. Chứng minh rằng $\Lambda$ là một độ đo ngoài metric, nên các tập đo được của nó chứa các tập Borel theo @exr:omeas-metric-outer.
2. Chứng minh rằng đoạn thẳng $[0, 1] \times \{0\}$ có $\Lambda$ bằng $1$.
3. Chứng minh rằng hình vuông đơn vị có $\Lambda$ bằng $\infty$.
:::
