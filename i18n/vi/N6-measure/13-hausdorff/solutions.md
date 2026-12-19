---
title: Lời giải
source: content/N6-measure/13-hausdorff/solutions.md
source_hash: "a900b85b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:haus-thin
1. $\sum_j d_j = 2^k 3^{-k} = (2/3)^k \to 0$. Điều này khớp với $m(C) = 0$ (@prop:omeas-cantor).
2. $\sum_j d_j^{\,s} = k \cdot k^{-s} = k^{1 - s}$. Với $s = \frac12$ nó bằng $\sqrt k \to \infty$, với $s = 1$ nó bằng $1$, và với $s = 2$ nó bằng $1/k \to 0$.
3. Mỗi phép tính dùng một phủ cho mỗi $k$. Một phủ khác có thể cho các tổng nhỏ hơn, và độ đo lấy cận dưới đúng trên mọi phủ.
:::

::: answer chk:haus-metric-outer
1. Đường kính là $\sqrt2$, khoảng cách giữa hai đỉnh đối diện. Khoảng cách là $1$.
2. Không. Khoảng cách giữa chúng là $0$, nên định nghĩa không đòi hỏi gì ở chúng.
3. Ở bước $\operatorname{dist}(x, A) > 0$ với $x \notin A$. Bước này làm cho $E \setminus A$ là hợp của $E_k$ và các vành $R_j$ với $j \ge k$.
:::

::: answer chk:haus-measure
1. $\mathcal{H}^0 = 3$ theo @prop:haus-counting. $\mathcal{H}^1 = 0$, vì ba điểm lập thành một δ-phủ có tổng $0$ với mọi $\delta$.
2. Mỗi cạnh là một đoạn thẳng có $\mathcal{H}^1 = 1$ (@ex:haus-segment), và các đỉnh có $\mathcal{H}^1 = 0$. Vậy bốn cạnh bỏ đi các đỉnh là các tập Borel rời nhau, và $\mathcal{H}^1 = 4$ theo @thm:haus-properties.
3. $\mathcal{H}^2 = \kappa_2 m_2 = \frac4\pi \cdot \pi = 4$.
:::

::: answer chk:haus-dimension
1. $\mathcal{H}^{1/2}(E) = \infty$ và $\mathcal{H}^2(E) = 0$ theo @thm:haus-jump, và $\dim_H E = 1$.
2. Đoạn thẳng có số chiều $1$ và $\mathbb{Q}^2$ đếm được, nên hợp có số chiều $\max(1, 0) = 1$ theo @prop:haus-countable-stability.
3. Ánh xạ $(x, y) \mapsto (x, 0)$ là Lipschitz với $L = 1$ và biến hình vuông, có số chiều $2$, lên một đoạn thẳng có số chiều $1$.
:::

::: answer chk:haus-self-similar
1. $5 \cdot 3^{-s} = 1$ cho $s = \log 5/\log 3 \approx 1.4650$.
2. $\operatorname{diam} U = 0.07$ và $3^{-3} \le 0.07 < 3^{-2}$, nên $k = 2$ và $\mu_c(U) \le 2^{-2} = \frac14$.
3. Với $V = (0, 1)$ các ảnh $(0, \frac12)$ và $(\frac12, 1)$ nằm trong $V$ và rời nhau. Tập hút là $[0, 1] = [0, \frac12] \cup [\frac12, 1]$, có số chiều $1$, và $2 \cdot 2^{-1} = 1$ cho $s = 1$.
:::

::: answer chk:haus-box
1. $5$: các hình vuông $[\frac j4, \frac{j+1}4) \times [0, \frac14)$ với $j = 0, \dots, 4$. Hình vuông cuối cùng chỉ cắt đoạn thẳng tại $(1, 0)$.
2. $0$. Một tập gồm $k$ điểm có $N_\delta \le k$, nên $\log N_\delta / \log(1/\delta) \to 0$.
3. $P$ điểm cắt nhiều nhất $P$ hộp, nên $N_\delta \le P$. Với $\delta$ nhỏ số đếm ngừng tăng và hệ số góc giảm dần về $0$.
:::

::: answer chk:haus-next
1. Phép thử của Carathéodory (@thm:omeas-caratheodory), trong chứng minh của @thm:haus-metric-borel. Tính duy nhất của các độ đo bất biến qua phép tịnh tiến (@thm:omeas-translation-unique) cũng trở lại trong @prop:haus-lebesgue-line.
2. Độ đo $\frac{\alpha_n}{2^n} \mathcal{H}^n$, nhờ hằng số chính xác $\kappa_n = 2^n/\alpha_n$.
:::

## Bài tập

::: solution exr:haus-middle-half
$2 \cdot 4^{-s} = 1$ cho $s = \log 2/\log 4 = \frac12$. Với $V = (0, 1)$ các ảnh $(0, \frac14)$ và $(\frac34, 1)$ nằm trong $V$ và rời nhau. Vậy điều kiện tập mở được thỏa, và @thm:haus-self-similar cho $\dim_H = \frac12$.
:::

::: solution exr:haus-finite
$\mathcal{H}^0(E) = k$ theo @prop:haus-counting. Với $s > 0$, $k$ tập một điểm lập thành một δ-phủ với mọi $\delta$, có tổng $k \cdot 0^s = 0$. Vậy $\mathcal{H}^s(E) = 0$ và $\dim_H E = 0$.
:::

::: solution exr:haus-delta-not-metric
$\operatorname{dist}(A, B) = \frac12 > 0$. Một tập duy nhất $\{0, \frac12\}$ có đường kính $\frac12 \le 1$ và phủ $A \cup B$, nên $\mathcal{H}^0_1(A \cup B) = 1$. Nhưng $\mathcal{H}^0_1(A) + \mathcal{H}^0_1(B) = 2$.
:::

::: solution exr:haus-heuristic
Mỗi $f_i(F)$ là compact, nên nó là một tập Borel. Theo @thm:haus-properties và @prop:haus-scaling,
$$ \mathcal{H}^t(F) = \sum_i \mathcal{H}^t(f_i(F)) = \sum_i r_i^t \, \mathcal{H}^t(F) . $$
Chia cho $\mathcal{H}^t(F) \in (0, \infty)$. Khi đó $\varphi(t) = 1$, và $\varphi$ có đúng một nghiệm.
:::

::: solution exr:haus-even-digits
Cho $f_a(x) = (x + a)/10$ với $a \in \{0, 2, 4, 6, 8\}$, các phép đồng dạng có tỉ số $\frac1{10}$. Tập $E$ là compact, vì nó là ảnh của không gian compact $\{0, 2, 4, 6, 8\}^{\mathbb{N}}$ qua ánh xạ liên tục $(a_k) \mapsto \sum_k a_k 10^{-k}$. Một số thuộc $E$ khi và chỉ khi nó bằng $(a_1 + y)/10$ với $y \in E$, nên $E = \bigcup_a f_a(E)$, và $E$ là tập hút theo @thm:cmap-hutchinson. Với $V = (0, 1)$ các ảnh $(\frac{a}{10}, \frac{a + 1}{10})$ rời nhau, nên điều kiện tập mở được thỏa. Khi đó $5 \cdot 10^{-s} = 1$ và $\dim_H E = \log 5/\log 10 \approx 0.6990$. Các bài kiểm thử Go tìm được $0.698970004336$ bằng phép chia đôi.
:::

::: solution exr:haus-carpet
Thảm là tập hút của $8$ ánh xạ $x/3 + a$ với $a \in \{0, \frac13, \frac23\}^2$ và $a \ne (\frac13, \frac13)$. Thật vậy các bước là các ảnh của $[0, 1]^2$ qua các lũy thừa của toán tử Hutchinson của @thm:cmap-hutchinson. Chúng giảm dần, và vì vậy chúng hội tụ tới giao của chúng. Với $V = (0, 1)^2$ các ảnh là các hình vuông mở rời nhau nằm trong $V$. Vậy $8 \cdot 3^{-s} = 1$ cho $\dim_H = \log 8/\log 3 \approx 1.8928$.
:::

::: solution exr:haus-one-over-n
$E$ đếm được, nên $\dim_H E = 0$. Đặt $M = \lfloor \delta^{-1/2} \rfloor$. Với $1 \le n < n' \le M$,
$$ \frac1n - \frac1{n'} \ge \frac{1}{n(n+1)} > \frac{1}{M^2} \ge \delta , $$
và hai điểm trong cùng một khoảng lưới cách nhau ít hơn $\delta$. Vậy các điểm $1/n$ với $n \le M$ nằm trong $M$ khoảng khác nhau, và $N_\delta(E) \ge M$. Các điểm còn lại nằm trong $[0, \frac{1}{M+1}] \subseteq [0, \delta^{1/2}]$, đoạn này cắt nhiều nhất $\delta^{1/2}/\delta + 1$ khoảng lưới. Vậy $N_\delta(E) \le 2\delta^{-1/2} + 1$. Cả hai cận cho $\log N_\delta(E)/\log(1/\delta) \to \frac12$. Các bài kiểm thử Go đếm được $N_\delta = 2^{k/2 + 1}$ với $\delta = 2^{-k}$ và $k = 10, 12, \dots, 24$, với hệ số góc $0.5000$.
:::

::: solution exr:haus-cantor-box
Các khoảng của $C_k$ là $[a, a + 3^{-k}]$, trong đó $a = \sum_{j \le k} e_j 3^{-j}$ với $e_j \in \{0, 2\}$ là một bội của $3^{-k}$. Cả hai đầu mút đều thuộc $C$. Vậy mỗi khoảng trong $2^k$ khoảng đặt điểm $a$ của riêng nó vào khoảng lưới $[a, a + 3^{-k})$ của riêng nó, và $N_{3^{-k}}(C) \ge 2^k$. Mỗi khoảng chỉ cắt các khoảng lưới bắt đầu tại $a$ và tại $a + 3^{-k}$, nên $N_{3^{-k}}(C) \le 2^{k+1}$. Khi đó
$$ \frac{k \log 2}{k \log 3} \le \frac{\log N_{3^{-k}}(C)}{\log 3^k} \le \frac{(k + 1) \log 2}{k \log 3} , $$
và theo @sec:haus-box chỉ cần các lũy thừa $\delta = 3^{-k}$. Các bài kiểm thử Go kiểm tra hai cận với $k = 1, \dots, 7$ trên các điểm của trò chơi hỗn loạn.
:::

::: solution exr:haus-unequal
Đặt $u = 2^{-s}$. Khi đó $2^{-s} + 4^{-s} = u + u^2 = 1$, nên $u = (\sqrt5 - 1)/2$ và $2^s = 1/u = (1 + \sqrt5)/2$. Với $V = (0, 1)$ các ảnh $(0, \frac12)$ và $(\frac34, 1)$ rời nhau, nên @thm:haus-self-similar cho $\dim_H F = \log\frac{1 + \sqrt5}{2}/\log 2 \approx 0.6942$.
:::

::: solution exr:haus-graph
Ánh xạ $g(x) = (x, f(x))$ có $|g(x) - g(y)| \le \sqrt{1 + L^2} \, |x - y|$. Vậy $\mathcal{H}^1(G) \le \sqrt{1 + L^2} \, \mathcal{H}^1([0, 1]) = \sqrt{1 + L^2}$ theo @prop:haus-lipschitz và @prop:haus-lebesgue-line. Phép chiếu $(x, y) \mapsto x$ là Lipschitz với $L = 1$ và biến $G$ lên $[0, 1]$, nên $1 \le \mathcal{H}^1(G)$. Khi đó $\dim_H G = 1$.
:::

::: solution exr:haus-metric-converse
Cho $\operatorname{dist}(A, B) > 0$ và đặt $K = \overline{A}$, một tập đóng. Mỗi điểm của $K$ có khoảng cách $0$ tới $A$, nên $K \cap B = \varnothing$. Dùng $E = A \cup B$ làm tập thử cho $K$: $E \cap K = A$ và $E \setminus K = B$. Vậy $\mu^*(A \cup B) = \mu^*(A) + \mu^*(B)$.
:::

::: solution exr:haus-content
Vì $\mathcal{H}^s_\infty \le \mathcal{H}^s_\delta \le \mathcal{H}^s$, một chiều là rõ ràng. Với $s = 0$, cả hai bằng $0$ chỉ khi $E = \varnothing$. Cho $s > 0$ và $\mathcal{H}^s_\infty(E) = 0$, và cho $\varepsilon > 0$. Có một phủ với $\sum_j (\operatorname{diam} U_j)^s < \varepsilon$. Khi đó mỗi $(\operatorname{diam} U_j)^s < \varepsilon$, nên phủ là một $\varepsilon^{1/s}$-phủ, và $\mathcal{H}^s_{\varepsilon^{1/s}}(E) < \varepsilon$. Với $\delta$ cố định và $\varepsilon \le \delta^s$ điều này cho $\mathcal{H}^s_\delta(E) \le \mathcal{H}^s_{\varepsilon^{1/s}}(E) < \varepsilon$. Vậy $\mathcal{H}^s_\delta(E) = 0$ với mọi $\delta$, và $\mathcal{H}^s(E) = 0$.
:::

::: solution exr:haus-hausdorff
Hàm Cantor có $c(x/3) = c(x)/2$ và $c(\frac23 + \frac{x}{3}) = \frac12 + c(x)/2$ với $x \in [0, 1]$, và $3^s = 2$.

1. Với $k = 0$ các đầu mút là $0$ và $1$, và $c(1) - c(0) = 1 = 1^s$. Các đầu mút của $C_{k+1}$ là $x'/3$ và $\frac23 + x'/3$ với các đầu mút $x'$ của $C_k$. Nếu $x = x'/3$ và $y = y'/3$, thì $c(y) - c(x) = \frac12 (c(y') - c(x')) \le \frac12 (3(y - x))^s = (y - x)^s$. Trường hợp $x, y \ge \frac23$ cũng như vậy. Nếu $x = x'/3$ và $y = \frac23 + y'/3$, thì tương tự $c(\frac13) - c(x) = \frac12 (c(1) - c(x')) \le u^s$ và $c(y) - c(\frac23) = \frac12 (c(y') - c(0)) \le v^s$, với $u = \frac13 - x$ và $v = y - \frac23$ trong $[0, \frac13]$. Vì $c(\frac13) = c(\frac23)$ và $t^s$ lõm,
$$ c(y) - c(x) \le u^s + v^s \le 2 \Big( \frac{u + v}{2} \Big)^s = \Big( \frac{3 (u + v)}{2} \Big)^s \le \Big( u + v + \frac13 \Big)^s = (y - x)^s , $$
ở đây đã dùng $2 = 3^s$, và $\frac32 (u + v) \le u + v + \frac13$ vì $u + v \le \frac23$.
2. Các đầu mút trù mật trong $C$ và $c$ liên tục, nên cận đúng với $x \le y$ trong $C$. Với $0 \le x \le y \le 1$, nếu $[x, y]$ không cắt $C$, thì $c(x) = c(y)$. Nếu không, cho $x^*$ và $y^*$ là điểm nhỏ nhất và điểm lớn nhất của $C \cap [x, y]$. Khi đó $c(x) = c(x^*)$, $c(y) = c(y^*)$ và $y^* - x^* \le y - x$.

Bây giờ cho $U \subseteq \mathbb{R}$ đóng và $[x_0, x_1] = [\inf U, \sup U] \cap [0, 1]$. Khi đó $\mu_c(U) \le \mu_c([x_0, x_1]) = c(x_1) - c(x_0) \le (\operatorname{diam} U)^s$, và $\mu_c(U) = 0$ nếu $U$ không cắt $[0, 1]$. @thm:haus-mass-distribution với $b = 1$ cho $\mathcal{H}^s(C) \ge 1$, và @prop:haus-cantor cho $\mathcal{H}^s(C) \le 1$.
:::

::: solution exr:haus-hutchinson
$3 \cdot 2^{-s} = 1$ cho $s = \log 3/\log 2 \approx 1.585$. Vì $[0, 1] = [0, \frac12] \cup [\frac14, \frac34] \cup [\frac12, 1]$, tập hút là $[0, 1]$, có số chiều $1 < s$. Nếu điều kiện tập mở được thỏa, phần (2) của @thm:haus-self-similar sẽ cho $\dim_H [0, 1] = s > 1$. Vậy nó không được thỏa. Chứng minh trực tiếp: nếu $V$ là một tập mở bị chặn khác rỗng có các ảnh rời nhau $f_i(V) \subseteq V$, thì @eq:omeas-dilation sẽ cho $m(V) \ge 3 \cdot \frac12 m(V)$, điều này sai vì $0 < m(V) < \infty$.
:::

::: solution exr:haus-compute
Bài kiểm thử Go chạy `ChaosGame` với hạt giống $1$, $10^6$ điểm sau $100$ bước đầu, và `BoxDim` với cơ số $2$. Các số đếm với $k = 4, \dots, 14$ là $8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987$, các số Fibonacci. Hệ số góc khớp được là $0.6944$, so với $\log\frac{1 + \sqrt5}{2}/\log 2 \approx 0.6942$. Các số Fibonacci không phải ngẫu nhiên. Vì $F = f_1(F) \cup f_2(F)$ với các bản sao có tỉ số $\frac12$ và $\frac14$, ta có thể chờ đợi $N_{2^{-k}} = N_{2^{-k+1}} + N_{2^{-k+2}}$. Tỉ số của các số đếm này dần tới $\frac{1 + \sqrt5}{2}$, nên hệ số góc dần tới số chiều.
:::

::: solution exr:haus-lean
Chứng minh dùng việc miền giá trị của một ánh xạ từ một kiểu đếm được là đếm được.

```lean
import Mathlib.Topology.MetricSpace.HausdorffDimension

theorem dimH_rationals : dimH (Set.range ((↑) : ℚ → ℝ)) = 0 :=
  (Set.countable_range _).dimH_zero
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
